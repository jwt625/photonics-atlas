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
