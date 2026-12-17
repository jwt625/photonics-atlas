"""pic_layouts harness (pic_layouts/harness/): frame, gds_tree C1 paths, netlist + schematic, LVS manifest export,
layer properties and the layout checks, on the template chip (tests/pic_layouts_toy.py). Skips when the `layout` extra
(klayout, gdstk, gdsfactory) is not installed: `uv sync --extra layout --extra dev --inexact`."""

from __future__ import annotations

import importlib
import json
from pathlib import Path
from typing import Any

import pytest

pytest.importorskip("klayout.db")
pytest.importorskip("gdstk")
pytest.importorskip("gdsfactory")

from tests.pic_layouts_toy import TEMPLATES, make_chip  # noqa: E402


def _mod(name: str) -> Any:
    return importlib.import_module(f"pic_layouts.harness.{name}")


@pytest.fixture(scope="module")
def chip(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return make_chip(tmp_path_factory.mktemp("toy") / "chip")


@pytest.fixture(scope="module")
def manifest(chip: Path) -> dict[str, Any]:
    lvs = _mod("lvs_export")
    st = lvs.LvsSettings(_mod("chipcfg").use(chip))
    lvs.export(st)
    assert lvs.check(st, None)
    out: dict[str, Any] = json.loads(st.manifest.read_text())
    return out


def test_frame_round_trip(chip: Path) -> None:
    cfg = _mod("chipcfg").use(chip)
    fr = cfg.frame
    assert fr.px_to_um(0, 3000) == (0.0, 0.0)  # image bottom-left = GDS origin (template: 4000 x 3000 px, 0.5 um/px)
    assert fr.px_to_um(100, 2900) == (50.0, 50.0)
    x, y = fr.um_to_px(*fr.px_to_um(123.0, 456.0))
    assert abs(x - 123.0) < 1e-9 and abs(y - 456.0) < 1e-9
    assert cfg.die_bbox_px() == (100.0, 100.0, 3900.0, 2900.0)
    assert cfg.layer("NET_LABEL") == (90, 0)


def test_missing_scale_raises(tmp_path: Path) -> None:
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "scale.yaml").write_text("image_px: {width: 10, height: 10}\n")
    with pytest.raises(KeyError):
        _mod("chipcfg").ChipConfig(tmp_path).um_per_px()


def test_gds_tree_selftest() -> None:
    res = _mod("gds_tree").selftest()
    assert res and all(r.endswith(" pass") for r in res), res


def test_template_netlist_clean() -> None:
    sch = _mod("schematic")
    nl = sch.load_netlist(TEMPLATES / "netlist.yaml")
    assert sch.validate_netlist(nl) == ([], [])
    s = sch.build_schematic(nl)
    kinds = {it["kind"] for it in s["items"]}
    assert kinds <= {"device", "wire", "label", "frame"} and "device" in kinds
    for it in s["items"]:
        for key in ("draw", "hit", "highlight"):
            assert sch.svg_issues(it[key]) == [], (key, it)
    x, y, w, h = s["viewBox"]
    for it in s["items"]:
        b = it["bbox"]
        assert x <= b[0] <= b[2] <= x + w and y <= b[1] <= b[3] <= y + h


def test_netlist_validation_negative() -> None:
    sch = _mod("schematic")
    nl = sch.load_netlist(TEMPLATES / "netlist.yaml")
    nl["instances"].append(dict(nl["instances"][0]))                       # duplicate id
    nl["instances"][1] = {**nl["instances"][1], "category": "nope"}        # unknown category
    nl["connections"].append({"from": "laser.o9", "to": "ghost.o1"})       # bad port, unknown instance, no tag
    err, warn = sch.validate_netlist(nl)
    text = "\n".join(err)
    assert "duplicates" in text and "category 'nope'" in text and "laser.o9" in text and "'ghost'" in text
    assert any("no provenance tag" in w for w in warn)


@pytest.mark.parametrize("frag, needle", [
    ('<rect x="0" y="0" width="1" height="1" onclick="x()"/>', "onclick"),
    ('<image href="a.png"/>', "image"),
    ('<rect style="fill:red"/>', "style"),
    ('<rect fill="url(#g)"/>', "fill"),
    ("<rect", "well-formed"),
])
def test_svg_issues_negative(frag: str, needle: str) -> None:
    issues = _mod("schematic").svg_issues(frag)
    assert issues and any(needle in i for i in issues), issues


def test_lvs_manifest(manifest: dict[str, Any], chip: Path) -> None:
    assert list(manifest)[:3] == ["schema", "design", "provenance"] and manifest["schema"] == "gdsjam.lvs/1"
    nl = _mod("schematic").load_netlist(chip / "netlist.yaml")
    ids = {x["id"] for x in nl["instances"]}
    comps = {c["id"]: c for c in manifest["components"]}
    assert set(comps) == ids
    assert {k for k, c in comps.items() if c["layout"]["match"] != "exact"} == {"drivers"}  # withheld
    assert all(len(c["layout"]["paths"]) == 1 for c in comps.values() if c["layout"]["match"] == "exact")
    assert comps["ps_top"]["layout"]["paths"] == ["/mzm/ps_top"]
    hier = {h["id"]: h for h in manifest["hierarchy"]}
    assert {"toy_tx", "src", "mzm", "out"} <= set(hier)
    assert hier["mzm"]["layout"]["paths"] == ["/mzm"] and "netlist gds_path" in hier["mzm"]["layout"]["note"]
    # the via waveguide splits one netlist connection into two manifest connections
    assert len(manifest["connections"]) == len(nl["connections"]) + 1
    assert all(c["from"] in comps and c["to"] in comps for c in manifest["connections"])
    sch = _mod("schematic")
    for it in manifest["schematic"]["items"]:
        assert all(sch.svg_issues(it.get(k, "")) == [] for k in ("draw", "hit", "highlight"))
    assert [(n["name"], n["labels"][0]["path"]) for n in manifest["nets"]] == [("mzm/ps_bot_e1", "/mzm"),
                                                                              ("mzm/ps_top_e1", "/mzm")]


def test_golden_paths_resolve(manifest: dict[str, Any], chip: Path) -> None:
    gt = _mod("gds_tree")
    g = json.loads((chip / "outputs" / "lvs" / "golden_paths.json").read_text())
    tree = gt.Tree(gt.read_gds(chip / "outputs" / "layout.gds"), "toy_tx")
    assert g["paths"] and all(tree.resolve(p["path"]) for p in g["paths"])


def test_lyp(chip: Path, manifest: dict[str, Any]) -> None:
    lyp = _mod("lyp")
    _mod("chipcfg").use(chip)
    gds = chip / "outputs" / "layout.gds"
    out = chip / "outputs" / "toy.lyp"
    groups, absent, present = lyp.build_entries(gds)
    out.write_bytes(lyp.to_xml(groups))
    assert sum(len(g["entries"]) for g in groups) == len(present) == 6 and "M1 41/0" in absent
    assert lyp.check(out, groups, None, gds) == 0


def test_checks_toy(chip: Path) -> None:
    ck = _mod("checks")
    _mod("chipcfg").use(chip)
    top = ck.load(chip / "outputs" / "layout.gds")
    res = ck.run(top)
    assert not ck.failed(res), res


def test_checks_selftest() -> None:
    assert _mod("checks").selftest()


# --- netlist schema pic-netlist/2: structural validation ---------------------------------------------------------
def _nl() -> dict[str, Any]:
    out: dict[str, Any] = _mod("schematic").load_netlist(TEMPLATES / "netlist.yaml")
    return out


def _errs(nl: dict[str, Any]) -> str:
    err, _warn = _mod("schematic").validate_netlist(nl)
    return "\n".join(err)


def _by_id(nl: dict[str, Any], iid: str) -> dict[str, Any]:
    out: dict[str, Any] = next(x for x in nl["instances"] if x["id"] == iid)
    return out


def test_netlist_rejects_block_parent_cycle() -> None:
    nl = _nl()
    nl["blocks"][0]["parent"] = "mzm"
    nl["blocks"][1]["parent"] = "src"
    assert "cycle" in _errs(nl)


def test_netlist_rejects_instance_parent_cycle() -> None:
    nl = _nl()
    _by_id(nl, "ps_top")["parent"] = "ps_bot"
    _by_id(nl, "ps_bot")["parent"] = "ps_top"
    assert "cycle" in _errs(nl)


def test_netlist_rejects_dotted_and_case_only_ids() -> None:
    nl = _nl()
    nl["instances"].append({**_by_id(nl, "tap"), "id": "tap.x"})
    nl["instances"].append({**_by_id(nl, "tap"), "id": "TAP"})
    text = _errs(nl)
    assert "'tap.x'" in text and "differs only in case" in text


def test_netlist_rejects_optical_port_used_twice() -> None:
    nl = _nl()
    nl["connections"].append({"from": "tap.o2", "to": "mpd.o1", "source": "[assumed] test"})
    assert "tap.o2 used in 2 connections" in _errs(nl)


def test_netlist_rejects_electrical_on_optical_port() -> None:
    nl = _nl()
    nl["connections"].append({"from": "pad_top.e1", "to": "comb.o1", "kind": "electrical",
                              "source": "[assumed] test"})
    assert "electrical connection on optical port comb.o1" in _errs(nl)


@pytest.mark.parametrize("src, needle", [
    ("[paper]", "locator"),
    ("[paper: Fig. 2]", "locator"),
    ("[assumed]", "reason"),
    ("[assumed] [measured: x]", "reason"),
])
def test_netlist_rejects_untraceable_tags(src: str, needle: str) -> None:
    nl = _nl()
    _by_id(nl, "tap")["source"] = src
    assert needle in _errs(nl)


def test_netlist_withheld_count_and_stated_counts() -> None:
    sch = _mod("schematic")
    nl = _nl()
    assert sch.validate_netlist(nl) == ([], [])
    nl["stated_counts"]["phase_shifters"]["count"] = 3
    assert "stated count phase_shifters" in _errs(nl)
    nl = _nl()
    _by_id(nl, "drivers")["withheld"] = ""
    assert "withheld" in _errs(nl)
    nl = _nl()
    _by_id(nl, "drivers")["count"] = 0
    assert "count" in _errs(nl)
    nl = _nl()
    _by_id(nl, "drivers")["gds_path"] = ["/mzm"]
    assert "withheld" in _errs(nl)
    nl = _nl()
    nl["nets"].append(nl["nets"][0])
    assert "nets" in _errs(nl)


def test_netlist_schema_v1_still_accepted() -> None:
    nl = _nl()
    nl["schema"] = "pic-netlist/1"
    assert _errs(nl) == ""
    nl["schema"] = "pic-netlist/9"
    assert "schema" in _errs(nl)


# --- LVS export: strict mode ------------------------------------------------------------------------------------
def _lvs_chip(tmp: Path, nl_edit: Any = None, **kw: Any) -> tuple[Any, bool, str]:
    """Toy chip with an edited netlist; export + check; (settings, ok, printed output)."""
    import contextlib
    import io

    import yaml

    chip_dir = make_chip(tmp / "chip", **kw)
    if nl_edit is not None:
        p = chip_dir / "netlist.yaml"
        nl = yaml.safe_load(p.read_text())
        nl_edit(nl)
        p.write_text(yaml.safe_dump(nl, sort_keys=False))
    lvs = _mod("lvs_export")
    st = lvs.LvsSettings(_mod("chipcfg").use(chip_dir))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        lvs.export(st)
        ok = lvs.check(st, None)
    return st, ok, buf.getvalue()


def _inst(nl: dict[str, Any], iid: str) -> dict[str, Any]:
    out: dict[str, Any] = next(x for x in nl["instances"] if x["id"] == iid)
    return out


def test_lvs_strict_clean_toy(tmp_path: Path) -> None:
    _st, ok, out = _lvs_chip(tmp_path)
    assert ok, out


def test_lvs_strict_none_without_withheld(tmp_path: Path) -> None:
    def edit(nl: dict[str, Any]) -> None:
        nl["instances"].append({**_inst(nl, "tap"), "id": "ghost", "name": "Ghost"})
        nl["stated_counts"].pop("pads")
    _st, ok, out = _lvs_chip(tmp_path, edit)
    assert not ok and "ghost" in out and "not withheld" in out


def test_lvs_strict_exact_with_two_paths(tmp_path: Path) -> None:
    _st, ok, out = _lvs_chip(tmp_path, placement={"tap#2": ("src", "dc_tap", 0, 300)})  # a second leaf named tap
    assert not ok and "tap" in out and "2 paths" in out


def test_lvs_strict_low_iou_on_located(tmp_path: Path) -> None:
    def edit(nl: dict[str, Any]) -> None:
        _inst(nl, "tap").update(conf="L", bbox_px=[3000, 100, 3050, 150])
    _st, ok, out = _lvs_chip(tmp_path, edit)
    assert not ok and "tap" in out and "IoU" in out


def test_lvs_strict_block_membership(tmp_path: Path) -> None:
    def edit(nl: dict[str, Any]) -> None:
        nl["blocks"][1]["gds_path"] = ["/out"]
    _st, ok, out = _lvs_chip(tmp_path, edit)
    assert not ok and "mzm" in out and "member paths inside" in out


def test_lvs_strict_expected_nets(tmp_path: Path) -> None:
    def edit(nl: dict[str, Any]) -> None:
        nl["nets"] = ["mzm/ps_top_e1", "mzm/heater_gnd"]
    _st, ok, out = _lvs_chip(tmp_path, edit)
    assert not ok and "mzm/heater_gnd" in out and "mzm/ps_bot_e1" in out


def test_lvs_withheld_is_not_a_finding(tmp_path: Path) -> None:
    st, ok, out = _lvs_chip(tmp_path)
    m = json.loads(st.manifest.read_text())
    drv = next(c for c in m["components"] if c["id"] == "drivers")
    assert ok and drv["layout"]["match"] == "none" and drv["layout"]["note"].startswith("withheld: ")
    rep = st.report.read_text()
    assert "Stated counts" in rep and "phase_shifters" in rep and "withheld" in rep


def test_lvs_gds_vertex_limit(tmp_path: Path) -> None:
    _st, ok, out = _lvs_chip(tmp_path, big_polygon_vertices=9000)
    assert not ok and "8190" in out


def test_lvs_generated_at_from_published_name(tmp_path: Path) -> None:
    st, _ok, _out = _lvs_chip(tmp_path)
    m = json.loads(st.manifest.read_text())
    assert m["provenance"]["generatedAt"] == "2026-01-01"  # template published_gds_name toy_tx_layout_20260101.gds


def test_lvs_check_writes_nothing(tmp_path: Path) -> None:
    import subprocess
    import sys

    st, _ok, _out = _lvs_chip(tmp_path)
    before = {p: p.stat().st_mtime_ns for p in st.out_dir.iterdir()}
    st.report.unlink()
    r = subprocess.run([sys.executable, "-m", "pic_layouts.harness.lvs_export", "--chip", str(st.chip.chip_dir),
                        "--check"], capture_output=True, text=True, check=False, cwd=Path(__file__).resolve().parents[1])
    assert r.returncode == 0, r.stdout + r.stderr
    assert not st.report.exists()
    assert {p: p.stat().st_mtime_ns for p in st.out_dir.iterdir()} == {p: t for p, t in before.items()
                                                                     if p != st.report}


# --- lyp --check and publish ------------------------------------------------------------------------------------
def _cli(*args: str) -> Any:
    import subprocess
    import sys

    return subprocess.run([sys.executable, "-m", *args], capture_output=True, text=True, check=False,
                          cwd=Path(__file__).resolve().parents[1])


def test_lyp_check_does_not_rewrite(tmp_path: Path) -> None:
    chip_dir = make_chip(tmp_path / "chip")
    r = _cli("pic_layouts.harness.lyp", "--chip", str(chip_dir))
    assert r.returncode == 0, r.stdout + r.stderr
    out = chip_dir / "outputs" / "toy_tx.lyp"
    out.write_bytes(out.read_bytes() + b"<!-- edited -->\n")
    stamp = out.stat().st_mtime_ns
    r = _cli("pic_layouts.harness.lyp", "--chip", str(chip_dir), "--check")
    assert r.returncode == 1 and "differs" in r.stdout, r.stdout + r.stderr
    assert out.stat().st_mtime_ns == stamp
    out.unlink()
    r = _cli("pic_layouts.harness.lyp", "--chip", str(chip_dir), "--check")
    assert r.returncode == 1 and not out.exists()


def _staged_chip(tmp: Path) -> Path:
    chip_dir = make_chip(tmp / "chip")
    for mod in (("pic_layouts.harness.lvs_export",), ("pic_layouts.harness.lyp",)):
        r = _cli(*mod, "--chip", str(chip_dir))
        assert r.returncode == 0, r.stdout + r.stderr
    return chip_dir


def test_publish_stage_date_and_lyp_rules(tmp_path: Path) -> None:
    chip_dir = _staged_chip(tmp_path)
    r = _cli("pic_layouts.harness.publish", "--chip", str(chip_dir), "stage", "--date", "2026-02-02")
    assert r.returncode != 0 and "2026-02-02" in r.stdout + r.stderr
    r = _cli("pic_layouts.harness.publish", "--chip", str(chip_dir), "stage", "--date", "2026-01-01")
    assert r.returncode == 0, r.stdout + r.stderr
    rec = json.loads((chip_dir / "outputs" / "publish" / "publish.json").read_text())
    assert sorted(f["name"] for f in rec["files"]) == ["toy_tx_layout_20260101.gds", "toy_tx_layout_20260101.lvs.json",
                                                       "toy_tx_layout_20260101.lyp"]
    (chip_dir / "config" / "lyp.yaml").unlink()
    r = _cli("pic_layouts.harness.publish", "--chip", str(chip_dir), "stage", "--date", "2026-01-01")
    assert r.returncode != 0 and "lyp.yaml" in r.stdout + r.stderr


def test_publish_verify_fails_cleanly(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import urllib.error
    import urllib.request

    chip_dir = _staged_chip(tmp_path)
    pub = _mod("publish")
    cfg = _mod("chipcfg").use(chip_dir)
    pub.stage(cfg, "2026-01-01")

    def nf(req: Any, timeout: float = 0) -> Any:
        raise urllib.error.HTTPError(str(getattr(req, "full_url", req)), 404, "Not Found", None, None)  # type: ignore[arg-type]

    monkeypatch.setattr(urllib.request, "urlopen", nf)
    assert pub.verify(cfg) is False  # every file FAIL, no traceback
    gds = chip_dir / "outputs" / "layout.gds"
    gds.write_bytes(gds.read_bytes() + b"\0" * 8)  # rebuilt after stage
    assert any("rebuilt" in x for x in pub.stale(cfg))


# --- schematic layout and PNG -----------------------------------------------------------------------------------
def test_schematic_tall_symbols_do_not_overlap() -> None:
    sch = _mod("schematic")
    nl = _nl()
    nl["instances"] += [{"id": f"x{k}", "name": f"X{k}", "category": "split", "block": "out", "symbol": "box",
                         "source": "[assumed] test"} for k in range(12)]
    nl["connections"] += [{"from": "tap.o3", "to": f"x{k}", "source": "[assumed] test"} for k in range(12)]
    nl["connections"] = [c for c in nl["connections"] if c.get("from") != "tap.o3" or c.get("to") != "mpd.o1"]
    nl["instances"].append({"id": "below", "name": "Below", "category": "split", "block": "out", "symbol": "box",
                            "source": "[assumed] test"})
    nl["connections"].append({"from": "comb", "to": "below", "source": "[assumed] test"})  # same column as tap
    boxes = [it["bbox"] for it in sch.build_schematic(nl)["items"] if it["kind"] == "device"]
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1], (a, b)


def test_schematic_png(tmp_path: Path) -> None:
    pytest.importorskip("pymupdf")
    from PIL import Image

    out = tmp_path / "s.png"
    r = _cli("pic_layouts.harness.schematic", str(TEMPLATES / "netlist.yaml"), "--png", str(out))
    assert r.returncode == 0 and out.exists(), r.stdout + r.stderr
    im = Image.open(out).convert("RGB")
    colors = {c for _n, c in im.getcolors(1 << 20) or []}
    assert (0x69, 0xF0, 0xAE) in colors  # phase-shifter category colour drawn (currentColor resolved)


# --- hierarchical schematic views (netlist `schematic: {views: true}`) --------------------------------------------
# sha256 of json.dumps(build_schematic(template netlist)) before the views amendment (2026-12-10): the flat output
# without the flag must stay byte-identical
FLAT_TOY_SHA256 = "fb37d0d47a91ce639a0bc3e7ec0e2b4c7fe6eb94ed375524976cb771cf136685"


def _views_nl() -> dict[str, Any]:
    nl = _nl()
    nl["schematic"] = {**(nl.get("schematic") or {}), "views": True}
    return nl


def _all_views(s: dict[str, Any]) -> list[tuple[str | None, dict[str, Any]]]:
    return [(None, s)] + [(v["id"], v) for v in s["views"]]


def test_schematic_flat_byte_identical_without_views() -> None:
    import hashlib

    sch = _mod("schematic")
    flat = sch.build_schematic(_nl())
    assert "views" not in flat and "title" not in flat
    assert hashlib.sha256(json.dumps(flat).encode()).hexdigest() == FLAT_TOY_SHA256
    nl = _nl()
    nl["schematic"] = {**(nl.get("schematic") or {}), "views": False}
    assert json.dumps(sch.build_schematic(nl)) == json.dumps(flat)


def test_schematic_views_toy() -> None:
    sch = _mod("schematic")
    nl = _views_nl()
    assert sch.validate_netlist(nl) == ([], [])
    s = sch.build_schematic(nl)
    assert s["title"] == "Toy transmitter"
    assert [(v["id"], v["parent"]) for v in s["views"]] == [("src", None), ("mzm", None), ("out", None)]
    blocks = {it["hier"]: it for it in s["items"] if it["kind"] == "block"}
    assert set(blocks) == {"src", "mzm", "out"} and all(b["open"] == k for k, b in blocks.items())
    assert blocks["mzm"]["comps"] == ["split", "ps_top", "ps_bot", "comb", "pad_top", "pad_bot", "drivers"]
    assert not [it for it in s["items"] if it["kind"] == "device"]  # every toy instance sits in a block
    # two block-to-block wires at the root (src -> mzm, mzm -> out); the via waveguide is the wire of src's view
    assert sum(1 for it in s["items"] if it["kind"] == "wire") == 2
    views = dict(_all_views(s))
    assert [it["comps"] for it in views["src"]["items"] if it["kind"] == "wire" and it["comps"]] == [["wg_1"]]
    ports = {(v, it["label"]) for v, vw in views.items() if v for it in vw["items"] if it["kind"] == "port"}
    assert ports == {("src", "Modulator"), ("mzm", "Source"), ("mzm", "Output"), ("out", "Modulator")}
    drawn = {x["id"] for x in nl["instances"] if x.get("schematic", True) and x["id"] != "wg_1"}
    devs = [c for _v, vw in _all_views(s) for it in vw["items"] if it["kind"] == "device" for c in it["comps"]]
    assert sorted(devs) == sorted(drawn)  # exactly one device item per drawn component
    for _v, vw in _all_views(s):
        x, y, w, h = vw["viewBox"]
        assert 1 / 3 - 1e-6 <= w / h <= 3 + 1e-6, vw["viewBox"]
        for it in vw["items"]:
            assert all(sch.svg_issues(it[k]) == [] for k in ("draw", "hit", "highlight")), it
            b = it["bbox"]
            assert x <= b[0] <= b[2] <= x + w and y <= b[1] <= b[3] <= y + h, (it["kind"], b, vw["viewBox"])


def _flow_nl(kind: str, route: str | None, views: bool, members: int = 1) -> dict[str, Any]:
    """Driver pad -> `members` heaters -> common pad, plus an optical link driver -> heater 0; `kind` and `route` apply
    to the pad-heater-pad links."""
    src = "[assumed] test"
    hint = {"route": route} if route else {}
    blocks = ("left", "mid", "right")
    nl: dict[str, Any] = {
        "schema": "pic-netlist/2", "chip": {"id": "flow_chip", "name": "Flow"},
        "categories": {"x": {"name": "Part", "color": "#40c4ff"}},
        "blocks": [{"id": b, "name": b.title(), "source": src} for b in blocks],
        "instances": [{"id": "drv", "name": "Driver", "category": "x", "block": "left", "source": src},
                      {"id": "com", "name": "Common", "category": "x", "block": "right", "source": src}]
        + [{"id": f"h{k}", "name": f"Heater {k}", "category": "x", "block": "mid", "source": src}
           for k in range(members)],
        "connections": [c for k in range(members) for c in (
            {"from": "drv", "to": f"h{k}", "kind": kind, **hint, "source": src},
            {"from": f"h{k}", "to": "com", "kind": kind, **hint, "source": src})],
        "schematic": {"dx": 110, "dy": 56, "views": views},
    }
    return nl


DASH = ' stroke-dasharray="4 3"'


@pytest.mark.parametrize("views", [False, True])
@pytest.mark.parametrize("members", [1, 4])  # 4: the heater view draws the links as buses (trunk, bus, taps)
def test_schematic_flow_wire_is_placed_like_optical_and_dashed(views: bool, members: int) -> None:
    sch = _mod("schematic")
    opt = sch.build_schematic(_flow_nl("optical", None, views, members))
    flow = sch.build_schematic(_flow_nl("electrical", "flow", views, members))
    n = 0
    for (vid, a), (_v, b) in zip(_all_views(opt), _all_views(flow), strict=True) if views else [((None, opt),
                                                                                              (None, flow))]:
        for x, y in zip(a["items"], b["items"], strict=True):
            assert DASH not in x["draw"]
            if x["kind"] == "wire":
                n += 1
                assert y["draw"].count(DASH) == 1 and sch.svg_issues(y["draw"]) == [], (vid, y["draw"])
                y = {**y, "draw": y["draw"].replace(DASH, "")}
            assert x == y, vid
    assert n >= 2 * members
    if not views:  # the default route enters the target from below and is dashed as before
        plain = sch.build_schematic(_flow_nl("electrical", None, views, members))
        wires = [it["draw"] for it in plain["items"] if it["kind"] == "wire"]
        assert all(DASH in w for w in wires)
        assert wires != [it["draw"] for it in flow["items"] if it["kind"] == "wire"]


def test_schematic_flow_wire_never_merges_with_optical() -> None:
    sch = _mod("schematic")
    nl = _flow_nl("electrical", "flow", True, members=2)
    nl["connections"] += [{"from": "drv", "to": f"h{k}", "source": "[assumed] test"} for k in range(2)]
    assert sch.validate_netlist(nl) == ([], [])
    root = sch.build_schematic(nl)
    wires = [it["draw"] for it in root["items"] if it["kind"] == "wire"]
    # left -> mid: one solid and one dashed wire, each for its own two links; mid -> right: one dashed wire
    assert len(wires) == 3 and all(">x2<" in w for w in wires)
    assert sum(DASH in w for w in wires) == 2


def test_netlist_rejects_bad_route() -> None:
    sch = _mod("schematic")
    assert sch.validate_netlist(_flow_nl("electrical", "flow", True)) == ([], [])
    for kind, route, needle in (("optical", "flow", "electrical connections only"),
                                ("electrical", "bottom", "route must be flow"), ("electrical", True, "route must be")):
        err, _warn = sch.validate_netlist(_flow_nl(kind, route, True))  # type: ignore[arg-type]
        assert len(err) == 2 and all(needle in e for e in err), err


def _many_wires_nl(symbol: str, fit: bool, n: int = 8) -> dict[str, Any]:
    """n pads of one block wired to one device `sink` (bottom side) and to a block of n heaters, so the pad view has a
    device, and a port box, with n electrical wires each."""
    src = "[assumed] test"
    return {
        "schema": "pic-netlist/2", "chip": {"id": "many_chip", "name": "Many"},
        "categories": {"x": {"name": "Part", "color": "#40c4ff"}},
        "blocks": [{"id": "bank", "name": "Bank A", "source": src}, {"id": "dc", "name": "Pads", "source": src}],
        "instances": [{"id": "sink", "name": "Sink", "category": "x", "block": "dc", "symbol": symbol, "source": src}]
        + [{"id": f"h{k}", "name": f"Heater {k}", "category": "x", "block": "bank", "source": src} for k in range(n)]
        + [{"id": f"p{k}", "name": f"Pad {k}", "category": "x", "block": "dc", "symbol": "pad", "source": src}
           for k in range(n)],
        "connections": [{"from": f"p{k}", "to": t, "kind": "electrical", "source": src}
                        for k in range(n) for t in (f"h{k}", "sink")],
        "schematic": {"views": True, **({"fit_ports": True} if fit else {})},
    }


@pytest.mark.parametrize("symbol", ["box", "pad", "phase", "coupler"])
def test_schematic_fit_ports_puts_every_wire_end_on_its_box(symbol: str) -> None:
    sch = _mod("schematic")
    n = 8
    off = sch.build_schematic(_many_wires_nl(symbol, False, n))
    assert sum(len(sch.wire_ends_off(v["items"])) for _id, v in _all_views(off)) > 0
    nl = _many_wires_nl(symbol, True, n)
    assert sch.validate_netlist(nl) == ([], [])
    views = dict(_all_views(sch.build_schematic(nl)))
    for vid, v in views.items():
        assert sch.wire_ends_off(v["items"]) == [], vid
    items = views["dc"]["items"]
    ends = [sch._polylines(it)[0][0][-1] for it in items if it["kind"] == "wire"]
    assert len(ends) == 2 * n
    port = next(it for it in items if it["kind"] == "port")
    sink = next(it for it in items if it["comps"] == ["sink"])
    for it, g in ((port, 0.0), (sink, 2.0)):  # its own n wires end on each box, at different places
        x, y, w, h = (float(q) for q in sch._NODE_RECT_RE.search(it["hit"] or it["draw"]).groups())
        own = {p for p in ends if x + g <= p[0] <= x + w - g and y + g - 0.1 <= p[1] <= y + h - g + 0.1}
        assert len(own) == n, (symbol, it["kind"])
    bad = _many_wires_nl(symbol, True)
    bad["schematic"]["fit_ports"] = "yes"
    assert any("fit_ports must be true or false" in e for e in sch.validate_netlist(bad)[0])


def test_schematic_png_shows_dashes(tmp_path: Path) -> None:
    """The PNG shows a dashed wire as the stroke-dasharray says: 4 on, 3 off along the line, also round a corner."""
    pymupdf = pytest.importorskip("pymupdf")
    sch = _mod("schematic")
    line = ('<polyline points="5,10 45,10 45,50" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.75" '
            'stroke-linejoin="round"{}/>')
    view = {"viewBox": [0, 0, 60, 60], "items": [{"kind": "wire", "comps": [], "draw": line.format(DASH)}]}
    pix = pymupdf.Pixmap(str(sch.write_png({}, view, tmp_path / "w.png", zoom=4.0)))
    s = pix.width / 60

    def lit(at: float) -> bool:  # distance along the line -> bright or background
        x, y = (5 + at, 10.0) if at <= 40 else (45.0, 10 + at - 40)
        return bool(pix.pixel(int(x * s), int(y * s))[0] > 100)

    for k in range(11):
        assert lit(7 * k + 2) and not lit(7 * k + 5.5), k
    solid = line.format("")
    assert sch._solid_dashes(solid) == solid


def test_schematic_views_merge_and_wrap() -> None:
    """127-arm style: a splitter block, one block of N parallel lanes, a combiner block. The root merges the N
    connections per block pair into one wire labelled xN; the lane view wraps into sub-columns to stay within 3:1."""
    sch = _mod("schematic")
    n = 64
    nl: dict[str, Any] = {
        "schema": "pic-netlist/2", "chip": {"id": "lanes_chip", "name": "Lanes"},
        "categories": {"s": {"name": "Star", "color": "#40c4ff"}, "d": {"name": "Delay", "color": "#ffd740"},
                       "wg": {"name": "Waveguide", "color": "#4dd0e1"}},
        "blocks": [{"id": b, "name": nm, "source": "[assumed] test"}
                   for b, nm in (("a", "Splitter"), ("lanes", "Lanes"), ("b", "Combiner"))],
        "instances": [{"id": "sp", "name": "Splitter", "category": "s", "block": "a", "symbol": "splitter",
                       "source": "[assumed] test"},
                      {"id": "cb", "name": "Combiner", "category": "s", "block": "b", "symbol": "combiner",
                       "source": "[assumed] test"}]
        + [{"id": f"d{k}", "name": f"Delay {k}", "category": "d", "block": "lanes", "source": "[assumed] test"}
           for k in range(n)]
        + [{"id": f"w{k}", "name": f"Route {k}", "category": "wg", "block": "lanes", "schematic": False,
            "source": "[assumed] test"} for k in range(n)],
        "connections": [{"from": "sp", "to": f"d{k}", "via": f"w{k}", "source": "[assumed] test"} for k in range(n)]
        + [{"from": f"d{k}", "to": "cb", "source": "[assumed] test"} for k in range(n)],
        "schematic": {"dx": 130, "dy": 40, "views": True},
    }
    assert sch.validate_netlist(nl) == ([], [])
    s = sch.build_schematic(nl)
    wires = [it for it in s["items"] if it["kind"] == "wire"]
    assert len(wires) == 2 and all(f">x{n}<" in it["draw"] for it in wires)
    lanes = next(v for v in s["views"] if v["id"] == "lanes")
    x, y, w, h = lanes["viewBox"]
    assert 1 / 3 <= w / h <= 3, lanes["viewBox"]
    xs = {it["bbox"][0] for it in lanes["items"] if it["kind"] == "device"}
    assert len(xs) >= 2  # wrapped into sub-columns
    assert sum(1 for it in lanes["items"] if it["kind"] == "wire" and it["comps"]) == n  # one tap per route
    # parallel lanes as buses: per side one trunk plus one bus per sub-column (no comps); out taps have no via
    plain = [it for it in lanes["items"] if it["kind"] == "wire" and not it["comps"]]
    assert len(plain) in {n + 2 + 2 * mm for mm in range(2, 5)}, len(plain)
    assert sum(1 for it in plain if f">x{n}<" in it["draw"]) == 2  # trunk labels
    assert sch._wrap_words("Spiral row 1", 11) == ["Spiral row 1"]  # no orphan number line


def test_schematic_views_shared_trunk_labels_do_not_overlap() -> None:
    """Electrical bundles from several blocks into one pad block share a trunk and run in lanes 3 units apart (the
    rizzo2023 d.c. views, D1385): their xN labels used to stack on each other (2 overlaps at the root, 3 in the pad
    view), and later sat beside the one riser all bundles shared. Every wire now has its own riser and its own lane
    line; every label stays clear of every other text and wire, on a horizontal run of its own wire, with its own
    wire as the nearest wire (`label_wire_nearest`)."""
    import re

    sch = _mod("schematic")
    src = "[assumed] test"
    banks = {"A": 10, "B": 10, "C": 2, "D": 2}
    inst: list[dict[str, Any]] = []
    conn: list[dict[str, Any]] = []
    for b, n in banks.items():
        for k in range(n):
            inst += [{"id": f"h{b}{k}", "name": f"Heater {b}{k}", "category": "h", "block": f"bank{b}",
                      "symbol": "phase", "ports": {"electrical": ["e1"]}, "source": src},
                     {"id": f"p{b}{k}", "name": f"Pad {b}{k}", "category": "p", "block": "top",
                      "ports": {"electrical": ["e1"]}, "source": src}]
            conn.append({"from": f"h{b}{k}.e1", "to": f"p{b}{k}.e1", "kind": "electrical", "source": src})
    nl: dict[str, Any] = {
        "schema": "pic-netlist/2", "chip": {"id": "trunk_chip", "name": "Trunk"},
        "categories": {"h": {"name": "Heater", "color": "#ff8a65"}, "p": {"name": "Pad", "color": "#ffd740"}},
        "blocks": [{"id": f"bank{b}", "name": f"Bank {b}", "source": src} for b in banks]
        + [{"id": "dc", "name": "d.c. I/O", "source": src},
           {"id": "top", "name": "Top pads", "parent": "dc", "source": src}],
        "instances": inst, "connections": conn, "schematic": {"dx": 110, "dy": 56, "views": True},
    }
    assert sch.validate_netlist(nl) == ([], [])
    s = sch.build_schematic(nl)
    for vid in (None, "dc"):
        v = dict(_all_views(s))[vid]
        assert sch.text_overlaps(v["items"]) == [], vid
        assert sch.label_wire_hits(v["items"]) == [], vid
        assert sch.label_wire_nearest(v["items"]) == [], vid
        wires = [it for it in v["items"] if it["kind"] == "wire"]
        labelled = [it for it in wires if "<text" in it["draw"]]
        assert sorted(sch._TEXT_RE.search(it["draw"])[5] for it in labelled) == ["x10", "x10", "x2", "x2"], vid
        routes = []
        for it in wires:
            nums = [float(t) for t in re.search(r'points="([^"]+)"', it["draw"])[1].replace(",", " ").split()]
            routes.append(list(zip(nums[::2], nums[1::2], strict=True)))
        ele = [pts for pts in routes if len(pts) == 5]  # stub, source riser, lane, target riser
        assert len({pts[1][0] for pts in ele}) == len(ele), vid  # one source riser x per wire
        assert len({pts[2][1] for pts in ele}) == len(ele), vid  # one lane line per wire
        for it in labelled:  # on a horizontal run of its own wire: above it (baseline 2.5 up) or below it
            m = sch._TEXT_RE.search(it["draw"])
            x, y, f = float(m[1]), float(m[2]), float(m[3])
            x0, _y0, x1, _y1 = sch.text_box(m[5], x, y, f, m[4])
            segs = list(zip(routes[wires.index(it)], routes[wires.index(it)][1:], strict=False))
            assert any(abs(a[1] - b[1]) < 1e-6 and min(a[0], b[0]) <= x0 and x1 <= max(a[0], b[0])
                       and (abs(a[1] - y - 2.5) < 0.11 or -0.1 <= y - a[1] - 0.75 * f <= 2.6)
                       for a, b in segs), (vid, it["draw"])


def test_schematic_lanes_run_below_crossed_nodes() -> None:
    """Electrical lanes into the bottom of a node run below every node their x-span crosses (rizzo2023 root view:
    the bank lanes ran through the Bank B and Bank D boxes), but never so low that the target risers cut a node
    under the target; the wires' end segments are excluded."""
    sch = _mod("schematic")
    box = {"dc": (0.0, 50.0, 60.0, 36.0), "a": (220.0, 40.0, 55.0, 26.0), "b": (220.0, 85.0, 55.0, 26.0)}
    riser = {0: 281.0, 1: 281.0}
    ext = {n: (x, y, x + w, y + h) for n, (x, y, w, h) in box.items()}
    base = sch._lane_base("dc", [0, 1], box, ext, set(), riser)
    assert base >= 111.0  # below box b (bottom 111), which the lanes from a cross at the old base 86
    for q in range(2):  # every lane clear of every node it passes
        lane = base + 6 + 3 * q
        assert not any(sch._seg_crosses((281.0, lane), (4.0 + 4 * q, lane), b) for b in box.values())
    box["under"] = (0.0, 100.0, 60.0, 20.0)  # a node right under the target: risers may not cut it
    ext["under"] = (0.0, 100.0, 60.0, 120.0)
    base = sch._lane_base("dc", [0, 1], box, ext, set(), riser)
    assert base + 6 + 3 <= 100.0 + 1e-9
    assert sch._lane_base("dc", [0, 1], box, ext, {"under"}, riser) >= 111.0  # isolated nodes move instead
    # a lane band already taken over the x-span (another target's lanes): the band goes below it, not on it
    assert sch._lane_base("dc", [0, 1], box, ext, {"under"}, riser, [(0.0, 115.5, 300.0, 118.5)]) >= 118.5
    # source risers: a riser from a (y 53) down to a lane at 130 starting at x 230 would cut box b (x 220-275, y
    # 85-111); it moves 6 past b's right edge, and stays put when nothing is in the way
    assert sch._riser_x(230.0, 53.0, 130.0, ext, set()) == 281.0
    assert sch._riser_x(281.0, 53.0, 130.0, ext, set()) == 281.0


# --- clear wires (netlist `schematic: {views: true, clear_wires: true}`) -------------------------------------------
def _node_item(nid: str, symbol: str, x: float, y: float, w: float, h: float) -> dict[str, Any]:
    draw = _mod("schematic").symbol_svg(symbol, x, y, w, h) + (
        f'<text x="{x + w / 2}" y="{y + h + 9}" font-size="9" fill="currentColor" text-anchor="middle">{nid}</text>')
    return {"kind": "device", "comps": [nid], "node": nid, "bbox": [x, y, x + w, y + h], "draw": draw, "hit": ""}


def _wires_view(*wires: tuple[str, str, list[tuple[float, float]]]) -> list[dict[str, Any]]:
    """Boxes a (0, 0), b (60, 0), c (120, 0), each 20 x 20, a terminator t (radius 4.2) centred at (70, 60)."""
    out = [_node_item(n, "box", x, 0, 20, 20) for n, x in (("a", 0), ("b", 60), ("c", 120))]
    out.append(_node_item("t", "terminator", 63, 53, 14, 14))
    for s, t, pts in wires:
        it = _mod("schematic")._wire_item([(float(x), float(y)) for x, y in pts], [], 7.0)
        out.append({**it, "ends": [s, t]})
    return out


@pytest.mark.parametrize(("wires", "want"), [
    # clean: side by side with a visible gap, and a crossing at a right angle
    ([("a", "b", [(20, 5), (60, 5)]), ("a", "b", [(20, 10), (60, 10)])], []),
    ([("a", "b", [(20, 10), (60, 10)]), ("t", "t", [(40, -20), (40, 60), (65.8, 60)])], [("end", "t -> t", "t")]),
    # through a box, along its edge
    ([("a", "c", [(20, 10), (120, 10)])], [("box", "a -> c", "b")]),
    ([("a", "c", [(20, 10), (30, 10), (30, 20.5), (110, 20.5), (110, 10), (120, 10)])], [("box", "a -> c", "b")]),
    # two wires on one line, nearly on one line, and end to end with a dash gap between
    ([("a", "b", [(20, 10), (60, 10)]), ("a", "b", [(20, 10.5), (60, 10.5)])], [("line", "a -> b", "a -> b")]),
    ([("a", "b", [(20, 10), (38, 10), (38, 5), (60, 5)]), ("b", "a", [(60, 10), (43, 10), (43, 15), (20, 15)])],
     [("line", "a -> b", "b -> a")]),
    # a corner of one on the other
    ([("a", "b", [(20, 10), (60, 10)]), ("a", "t", [(20, 15), (40, 15), (40, 10), (50, 10.0), (50, 60), (65.8, 60)])],
     [("line", "a -> b", "a -> t")]),
    ([("a", "b", [(20, 10), (60, 10)]), ("t", "a", [(65.8, 60), (40, 60), (40, 10)])],
     [("end", "t -> a", "a"), ("touch", "a -> b", "t -> a")]),
    # ends: on the circle, 2.8 short of it, on the wrong box
    ([("a", "t", [(20, 10), (40, 10), (40, 60), (65.8, 60)])], []),
    ([("a", "t", [(20, 10), (40, 10), (40, 60), (63, 60)])], [("end", "a -> t", "t")]),
    ([("a", "c", [(20, 10), (60, 10)])], [("end", "a -> c", "c"), ("box", "a -> c", "b")]),
    # through a name
    ([("a", "c", [(20, 10), (40, 10), (40, 26), (110, 26), (110, 10), (120, 10)])], [("name", "a -> c", "b")]),
])
def test_wire_clashes(wires: list[Any], want: list[tuple[str, str, str]]) -> None:
    assert sorted(_mod("clear_wires").wire_clashes(_wires_view(*wires))) == sorted(want)


def _tangle_nl(symbol: str, clear: bool) -> dict[str, Any]:
    """One block with what used to mislead: a device with guides, r.f. pads (into the bottom side) and d.c. leads, a
    blind end beside the input guide, two parts of one column wired to each other, a wire back, a part without wires."""
    src = "[assumed] test"
    parts = {"dev": symbol, "end": "terminator", "g1": "pad", "s": "pad", "g2": "pad", "pd": "pd", "mon": "box",
             "spare": "edge", "low": "phase"}
    inst = [{"id": i, "name": i, "category": "x", "block": "unit", "symbol": s, "source": src} for i, s in parts.items()]
    inst += [{"id": i, "name": i, "category": "x", "block": i[:3], "source": src}
             for i in ("inp0", "out0", "dcp0", "dcp1", "dcp2")]
    opt = [("inp0", "dev"), ("inp0", "low"), ("end", "dev"), ("dev", "pd"), ("dev", "out0"), ("low", "out0"),
           ("pd", "mon")]
    ele = [("dev", "g1"), ("dev", "s"), ("dev", "g2"), ("dev", "dcp0"), ("dev", "dcp1"), ("pd", "dcp2"), ("low", "dcp0"),
           ("dev", "low"), ("mon", "dev")]
    return {
        "schema": "pic-netlist/2", "chip": {"id": "tangle", "name": "Tangle"},
        "categories": {"x": {"name": "Part", "color": "#40c4ff"}},
        "blocks": [{"id": b, "name": n, "source": src} for b, n in (
            ("inp", "Inputs"), ("unit", "Unit"), ("out", "Outputs"), ("dcp", "Pads"))],
        "instances": inst,
        "connections": [{"from": a, "to": b, "source": src} for a, b in opt]
        + [{"from": a, "to": b, "kind": "electrical", "source": src} for a, b in ele],
        "schematic": {"views": True, **({"clear_wires": True} if clear else {"fit_ports": True})},
    }


@pytest.mark.parametrize("symbol", ["box", "amp", "splitter", "ring", "phase", "pad", "gc", "edge", "terminator",
                                    "crossing", "awg"])
def test_schematic_clear_wires_leaves_no_clash(symbol: str) -> None:
    sch, cw = _mod("schematic"), _mod("clear_wires")
    old, nl = _tangle_nl(symbol, False), _tangle_nl(symbol, True)
    assert sch.validate_netlist(nl) == ([], [])
    kinds = {k for x in cw.view_clashes(sch.build_schematic(old)).values() for k, _a, _b in x}
    assert {"box", "line"} <= kinds  # what the setting is for
    s = sch.build_schematic(nl)
    assert cw.clash_lines(s) == []
    if symbol == "ring":
        assert json.dumps(sch.build_schematic(nl)) == json.dumps(s)
    assert [v["id"] for v in s["views"]] == ["inp", "unit", "out", "dcp"]
    unit = next(v for v in s["views"] if v["id"] == "unit")
    wires = {tuple(it["ends"]): it["draw"] for it in unit["items"] if it["kind"] == "wire"}
    assert len(wires) == 15 and sum(DASH in d for d in wires.values()) == 8  # (two pad leads merged to x2)
    assert DASH not in wires[("end", "dev")] and DASH in wires[("dev", "s")]
    fits = [v["fit"] for v in [s, *s["views"]]]
    assert all(f["main_px"] >= 9 and (f["secondary_px"] or 7) >= 7 for f in fits), fits
    for v in [s, *s["views"]]:
        assert sch.label_wire_nearest(v["items"]) == [], v.get("id")
        x, y, w, h = v["viewBox"]
        for it in v["items"]:
            assert [i for k in ("draw", "hit", "highlight") for i in sch.svg_issues(it[k])] == []
            b = it["bbox"]
            assert x <= b[0] <= b[2] <= x + w and y <= b[1] <= b[3] <= y + h, it["kind"]


def test_clear_wires_needs_views() -> None:
    sch = _mod("schematic")
    nl = _tangle_nl("box", True)
    for sc, needle in (({"clear_wires": True}, "needs views: true"), ({"views": True, "clear_wires": 1}, "true or false")):
        assert any(needle in e for e in sch.validate_netlist({**nl, "schematic": sc})[0]), sc


def test_lvs_reports_clashes_of_clear_wires(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                            capsys: pytest.CaptureFixture[str]) -> None:
    import yaml

    chip_dir = make_chip(tmp_path / "chip")
    p = chip_dir / "netlist.yaml"
    nl = yaml.safe_load(p.read_text())
    nl["schematic"] = {**nl["schematic"], "views": True, "clear_wires": True}
    p.write_text(yaml.safe_dump(nl, sort_keys=False))
    lvs, cw = _mod("lvs_export"), _mod("clear_wires")

    def run() -> tuple[bool, str, Any]:
        st = lvs.LvsSettings(_mod("chipcfg").use(chip_dir))
        lvs.export(st)
        capsys.readouterr()
        return lvs.check(st, None), capsys.readouterr().out, st

    ok, out, st = run()
    assert ok and "schematic clear_wires: 0 findings in 4 views" in out
    m = json.loads(st.manifest.read_text())
    assert "ends" not in st.manifest.read_text() and "node" not in m["schematic"]["items"][-1]
    m["schematic"]["views"][0]["items"].pop(0)  # a manifest that no longer shows what the netlist gives
    st.manifest.write_text(json.dumps(m))
    assert not lvs.check(st, None)
    assert "schematic view src: drawn differently" in capsys.readouterr().out
    # a wire that stops short of its symbol reaches the strict findings with the view and both names
    item = cw._wire_item
    monkeypatch.setattr(cw, "_wire_item", lambda pts, *a, **k: item([*pts[:-1], (pts[-1][0] - 4, pts[-1][1])], *a, **k))
    ok, out, _st = run()
    assert not ok and 'strict: schematic view mzm: "' in out and "does not end on" in out


def _views_manifest(tmp: Path) -> tuple[Any, dict[str, Any]]:
    import yaml

    chip_dir = make_chip(tmp / "chip")
    p = chip_dir / "netlist.yaml"
    nl = yaml.safe_load(p.read_text())
    nl["schematic"] = {**(nl.get("schematic") or {}), "views": True}
    p.write_text(yaml.safe_dump(nl, sort_keys=False))
    lvs = _mod("lvs_export")
    st = lvs.LvsSettings(_mod("chipcfg").use(chip_dir))
    lvs.export(st)
    return st, json.loads(st.manifest.read_text())


def test_lvs_views_export_and_strict_checks(tmp_path: Path) -> None:
    import contextlib
    import io

    lvs = _mod("lvs_export")
    st, m = _views_manifest(tmp_path)
    s = m["schematic"]
    assert list(s) == ["viewBox", "groups", "items", "title", "views"]
    assert [list(v) for v in s["views"]] == [["id", "parent", "title", "viewBox", "groups", "items"]] * 3
    assert {g["id"] for g in s["groups"]} == {"src", "mzm", "out"}
    assert [g["id"] for g in s["views"][1]["groups"]] == ["mzm"]
    with contextlib.redirect_stdout(io.StringIO()):
        assert lvs.check(st, None)
    drawn = lvs.nl_drawn(st)
    assert lvs.check_views(s, m["hierarchy"], m["components"], drawn) == []

    def broken(edit: Any) -> str:
        s2 = json.loads(json.dumps(s))
        edit(s2)
        return "\n".join(lvs.check_views(s2, m["hierarchy"], m["components"], drawn))

    dev = next(it for it in s["views"][0]["items"] if it["kind"] == "device")
    assert "2 device items" in broken(lambda x: x["views"][1]["items"].append(dev))
    assert "without a device item" in broken(lambda x: x["views"][0]["items"].remove(
        next(it for it in x["views"][0]["items"] if it["kind"] == "device")))
    blk = next(i for i, it in enumerate(s["items"]) if it["kind"] == "block")
    assert "comps differ" in broken(lambda x: x["items"][blk]["comps"].pop())
    assert "not a view" in broken(lambda x: x["items"][blk].update(open="nowhere"))
    assert "not a hierarchy node" in broken(lambda x: x["views"][0].update(id="ghost"))
    assert "parent cycle" in broken(lambda x: [x["views"][0].update(parent="mzm"), x["views"][1].update(parent="src")])
    assert "duplicate ids" in broken(lambda x: x["views"].append(x["views"][0]))
    # block members by subsystem membership, not by hierarchy node ids: a component without its own hierarchy node
    # still belongs to its subsystem's block
    mzm_i = next(i for i, it in enumerate(s["items"]) if it["kind"] == "block" and it["hier"] == "mzm")
    gone = s["items"][mzm_i]["comps"][0]
    h2 = [h for h in m["hierarchy"] if h["id"] != gone]
    assert lvs.check_views(s, h2, m["components"], drawn) == []
    s3 = json.loads(json.dumps(s))
    s3["items"][mzm_i]["comps"].remove(gone)
    assert "comps differ" in "\n".join(lvs.check_views(s3, h2, m["components"], drawn))
    # wire-only components (vias): exactly one comps-bearing item across all views
    vias = lvs.nl_vias(st)
    assert vias and lvs.check_views(s, m["hierarchy"], m["components"], drawn, vias) == []
    via = sorted(vias)[0]

    def via_items(x: dict[str, Any]) -> list[dict[str, Any]]:
        return [it for v in [x, *x["views"]] for it in v["items"] if it["kind"] == "wire" and via in it["comps"]]

    def drop_via(x: dict[str, Any]) -> None:
        for it in via_items(x):
            it["comps"] = []

    def dup_via(x: dict[str, Any]) -> None:
        x["items"].append(json.loads(json.dumps(via_items(x)[0])))

    for edit in (drop_via, dup_via):
        s4 = json.loads(json.dumps(s))
        edit(s4)
        assert "wire-only components" in "\n".join(lvs.check_views(s4, m["hierarchy"], m["components"], drawn, vias))
    # the same through the manifest file: check() fails
    s["views"][1]["items"].append(dev)
    st.manifest.write_text(json.dumps(m))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert not lvs.check(st, None, write=False)
    assert "2 device items" in out.getvalue()


def test_lvs_group_box_float_tolerance(tmp_path: Path) -> None:
    """A group box on the view-box edge passes with float noise (1e-13) and fails when it is really outside."""
    import contextlib
    import io

    lvs = _mod("lvs_export")
    st, m = _views_manifest(tmp_path)

    def check(side: int, off: float) -> tuple[bool, str]:
        m2 = json.loads(json.dumps(m))
        v = m2["schematic"]["views"][1]
        x, y, w, h = v["viewBox"]
        v["groups"][0]["bbox"][side] = (x, y, x + w, y + h)[side] + (off if side > 1 else -off)
        st.manifest.write_text(json.dumps(m2))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            ok = lvs.check(st, None, write=False)
        return ok, out.getvalue()

    for side in range(4):
        ok, text = check(side, 1e-12)
        assert ok, text
        ok, text = check(side, 1e-3)
        assert not ok and "inside the viewBox" in text


def test_lvs_generated_at_revision_suffix() -> None:
    """generatedAt from published_gds_name: `_YYYYMMDD.gds` or `_YYYYMMDDr<N>.gds` with N >= 1, as publish stage."""
    lvs = _mod("lvs_export")
    st = lvs.LvsSettings.__new__(lvs.LvsSettings)
    st.date, st.provenance = None, {}
    for name, ok in (("x_layout_20261210.gds", True), ("x_layout_20261210r2.gds", True),
                     ("x_layout_20261210r12.gds", True), ("x_layout_20261210r0.gds", False),
                     ("x_layout_20261210r01.gds", False)):
        st.gds_file = name
        try:
            assert st.generated_at() == "2026-12-10"
            assert ok, name
        except KeyError:
            assert not ok, name


def test_publish_stage_revision_suffix(tmp_path: Path) -> None:
    import yaml

    chip_dir = make_chip(tmp_path / "chip")
    for name, key, ext in (("lvs.yaml", "published_gds_name", "gds"), ("lyp.yaml", "hf_name", "lyp")):
        p = chip_dir / "config" / name
        d = yaml.safe_load(p.read_text())
        d[key] = f"toy_tx_layout_20260101r2.{ext}"
        p.write_text(yaml.safe_dump(d, sort_keys=False))
    for mod in ("pic_layouts.harness.lvs_export", "pic_layouts.harness.lyp"):
        r = _cli(mod, "--chip", str(chip_dir))
        assert r.returncode == 0, r.stdout + r.stderr
    m = json.loads((chip_dir / "outputs" / "lvs" / "toy_tx.lvs.json").read_text())
    assert m["provenance"]["generatedAt"] == "2026-01-01" and m["design"]["gdsFile"] == "toy_tx_layout_20260101r2.gds"
    r = _cli("pic_layouts.harness.publish", "--chip", str(chip_dir), "stage", "--date", "2026-01-01")
    assert r.returncode == 0, r.stdout + r.stderr
    rec = json.loads((chip_dir / "outputs" / "publish" / "publish.json").read_text())
    assert sorted(f["name"] for f in rec["files"]) == ["toy_tx_layout_20260101r2.gds",
                                                       "toy_tx_layout_20260101r2.lvs.json",
                                                       "toy_tx_layout_20260101r2.lyp"]
    r = _cli("pic_layouts.harness.publish", "--chip", str(chip_dir), "stage", "--date", "2026-01-02")
    assert r.returncode != 0 and "r<N>" in r.stdout + r.stderr


# --- negative-test helper and chip runner -------------------------------------------------------------------------


def test_negtest_helper(tmp_path: Path) -> None:
    nt = _mod("negtest")
    chip_dir = make_chip(tmp_path / "chip")
    _mod("chipcfg").use(chip_dir)
    gds = chip_dir / "outputs" / "layout.gds"
    v = nt.Variant(gds)
    v.rename("mzm", "ps_top", "ps_x")
    v.move("top", "out", 5.0)
    v.delete_instance("mzm", "comb")  # mmi1x2 is still used by split: not pruned
    assert v.delete_label("mzm", r"^ps_bot_e1$") == 1
    p = v.write(tmp_path / "v.gds")
    v2 = nt.Variant(p)
    names = {i.property(0) for i in v2.cell("mzm").each_inst()}
    assert "ps_x" in names and "ps_top" not in names and "comb" not in names and v2.layout.cell("mmi1x2") is not None
    assert v2.inst("top", "out").dcplx_trans.disp.x == pytest.approx(1805.0)
    with pytest.raises(ValueError):
        v2.cut_metal("pad_100", "M3", (500, 500, 600, 600))
    with pytest.raises(KeyError):
        v2.inst("mzm", "nope")
    out = tmp_path / "neg"
    cases = [
        nt.Case("bridge", "metal", "M3 bridge between the two pads",
                lambda v: v.add_box("mzm", "M3", (240, -160, 260, 160))),
        nt.Case("cut", "metal", "pad split: an unlabelled floating half", lambda v: v.cut_metal("pad_100", "M3",
                                                                                                (40, -1, 60, 101))),
        nt.Case("label", "metal", "net label deleted", lambda v: v.delete_label("mzm", "ps_top_e1")),
    ]
    assert nt.run_cases(chip_dir, cases, out=out) == 0
    assert sorted(x.name for x in out.iterdir()) == ["neg_bridge.log", "neg_cut.log", "neg_label.log"]  # copies removed
    harmless = [nt.Case("noop", "metal", "label moved within its pad", lambda v: v.move_label("mzm", "ps_top_e1",
                                                                                              260, 210))]
    assert nt.run_cases(chip_dir, harmless, out=out) == 1
    assert (out / "neg_noop.gds").is_file()  # kept for inspection when a case is not caught


@pytest.mark.parametrize("num", [int, float])
def test_negtest_shifts_by_the_vector(tmp_path: Path, num: Any) -> None:
    """move and shift_layer translate by (dx, dy) um for integers as for floats (two integers given to kdb.DTrans are
    a rotation code and a mirror flag)."""
    nt = _mod("negtest")
    chip_dir = make_chip(tmp_path / "chip")
    _mod("chipcfg").use(chip_dir)
    v = nt.Variant(chip_dir / "outputs" / "layout.gds")
    for dx, dy in ((0, 12), (1, 0), (3, -2)):
        t0 = v.inst("top", "out").dcplx_trans
        v.move("top", "out", num(dx), num(dy))
        t1 = v.inst("top", "out").dcplx_trans
        assert (t1.disp.x - t0.disp.x, t1.disp.y - t0.disp.y) == pytest.approx((dx, dy))
        assert (t1.angle, t1.is_mirror(), t1.mag) == (t0.angle, t0.is_mirror(), t0.mag)
        shapes = v.cell("heater_ps").shapes(v.layer("HEATER"))
        b0 = next(iter(shapes.each())).dbox
        assert v.shift_layer("heater_ps", "HEATER", num(dx), num(dy)) == 1
        b1 = next(iter(shapes.each())).dbox
        assert (b1.left, b1.bottom, b1.right, b1.top) == pytest.approx(
            (b0.left + dx, b0.bottom + dy, b0.right + dx, b0.top + dy))


def test_negtest_shift_layer_active(tmp_path: Path) -> None:
    """shift_layer moves one layer of a cell (children kept); the toy heater shifted off its arm fails `active`, the
    unshifted toy passes it, and a heater moved along its arm still passes."""
    nt = _mod("negtest")
    chip_dir = make_chip(tmp_path / "chip")
    _mod("chipcfg").use(chip_dir)
    gds = chip_dir / "outputs" / "layout.gds"
    v = nt.Variant(gds)
    assert v.shift_layer("heater_ps", "HEATER", 0.0, 5.0) == 1
    box = next(iter(v.cell("heater_ps").shapes(v.layer("HEATER")).each())).dbox
    assert (box.bottom, box.top) == pytest.approx((4.0, 6.0))
    with pytest.raises(ValueError):
        v.shift_layer("dfb", "HEATER", 1.0)
    code, text = nt.run_checks(chip_dir, gds, "active")  # own process: a second toy import renames cells in-process
    assert code == 0 and "used 2x" in text, text
    out = tmp_path / "neg"
    cases = [nt.Case("heater_off", "active", "heater strip 5 um off its arm",
                     lambda v: v.shift_layer("heater_ps", "HEATER", 0.0, 5.0))]
    assert nt.run_cases(chip_dir, cases, out=out) == 0
    assert "OFF-CORE" in (out / "neg_heater_off.log").read_text()
    along = [nt.Case("along", "active", "heater moved along its arm", lambda v: v.shift_layer("heater_ps", "HEATER",
                                                                                               20.0))]
    assert nt.run_cases(chip_dir, along, out=out) == 1


def test_runner(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    run = _mod("run")
    chip_dir = make_chip(tmp_path / "toy-chip")
    pkg = tmp_path / "pkgroot" / "toy_chip_pkg"
    pkg.mkdir(parents=True)
    (pkg / "__init__.py").write_text("")
    (pkg / "build.py").write_text(
        "from pathlib import Path\n"
        "from tests.pic_layouts_toy import build_gds\n"
        f"OUT = Path({str(chip_dir / 'outputs' / 'layout.gds')!r})\n"
        "def main() -> None:\n"
        "    build_gds(OUT)\n")
    monkeypatch.syspath_prepend(str(tmp_path / "pkgroot"))
    with pytest.raises(SystemExit):
        run.Chip(chip_dir)  # outside pic_layouts/chips without an explicit module
    rc = run.main(["--chip", str(chip_dir), "build", "lvs", "lyp"], module="toy_chip_pkg")
    assert rc == 0
    logs = sorted(p.name.split("_")[1] for p in (chip_dir / ".scratch").glob("run_*.log"))
    assert logs == ["build", "lvs", "lyp"]
    assert (chip_dir / "outputs" / "lvs").is_dir() and (chip_dir / "outputs" / "toy_tx.lyp").is_file()
    (pkg / "build.py").write_text("def main() -> int:\n    return 0\n")  # writes nothing: build must fail
    import sys as _sys
    _sys.modules.pop("toy_chip_pkg.build", None)
    assert run.main(["--chip", str(chip_dir), "build"], module="toy_chip_pkg") == 1
