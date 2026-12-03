"""Checker tests for the `lit` corpus of scripts/ofc_headers.py (DevLog-011 D350-D358): the committed lit pilot passes,
and mutations of prose statements, header slots, locators and membership designations are errors. Uses the local
literature cache (references/, cache/literature/merged.jsonl); skips without it."""

from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml

from photonics_atlas.orgmatch import Matcher
from photonics_atlas.paths import ROOT

PILOT = ROOT / "data" / "_staging" / "people" / "lit_headers" / "pilot"
needs_cache = pytest.mark.skipif(
    not (ROOT / "cache" / "literature" / "merged.jsonl").exists() or not (ROOT / "references" / "kim2019").is_dir(),
    reason="literature cache not present",
)
Mut = Callable[[list[dict[str, Any]]], Any]


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("ofc_headers", ROOT / "scripts" / "ofc_headers.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["ofc_headers"] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def env(matcher: Matcher) -> dict[str, Any]:
    from photonics_atlas.csvio import read_csv
    from photonics_atlas.paths import REGISTRY

    oh = _load()
    return {
        "oh": oh,
        "meta": oh.lit_papers(),
        "dup": oh.lit_duplicates(),
        "m": matcher,  # session fixture (conftest.py), read-only
        "orgs": {r["org_id"]: r for r in read_csv(REGISTRY / "organizations.csv")},
    }


def _run(
    env: dict[str, Any], tmp: Path, mutate: Mut | None, only: str = "", src: Path = PILOT
) -> tuple[list[str], Path]:
    oh = env["oh"]
    d = tmp / src.name
    d.mkdir(parents=True)
    shutil.copy(src / "papers.csv", d / "papers.csv")
    data = oh.load_yaml((src / "headers.yaml").read_text(encoding="utf-8"))
    if only:
        data = [x for x in data if x["source_id"] == f"lit:{only}"]
    if mutate:
        mutate(data)
    (d / "headers.yaml").write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    log = oh.RunLog("lit_headers_test", True, log_dir=tmp / "logs")
    with log:
        ck = oh.Check(log)
        oh.check_batch(d, ck, env["meta"], {}, {}, env["dup"], env["m"], env["orgs"], {}, True, spec=oh.LIT)
    return list(ck.errors), d


def _p(data: list[dict[str, Any]], code: str) -> dict[str, Any]:
    return next(p for p in data if p["source_id"] == f"lit:{code}")


def _aff(data: list[dict[str, Any]], code: str, i: int) -> dict[str, Any]:
    return _p(data, code)["affiliations"][i]  # type: ignore[no-any-return]


def _au(data: list[dict[str, Any]], code: str, i: int) -> dict[str, Any]:
    return _p(data, code)["authors"][i]  # type: ignore[no-any-return]


@pytest.fixture(scope="module")
def clean_pilot(env: dict[str, Any], tmp_path_factory: pytest.TempPathFactory) -> tuple[list[str], Path]:
    """One checker run of the unchanged lit pilot, shared read-only by the clean and rows tests."""
    return _run(env, tmp_path_factory.mktemp("clean_lit_pilot"), None)


@needs_cache
def test_lit_pilot_is_clean(env: dict[str, Any], clean_pilot: tuple[list[str], Path]) -> None:
    errors, d = clean_pilot
    assert errors == []
    assert env["oh"].stamp_ok(d)


CASES: dict[str, tuple[str, Mut, str]] = {
    "prose author in the wrong statement": (
        "kim2019",
        lambda d: _au(d, "kim2019", 11).update(markers=["P7"]),
        "is not named in the statement subject",
    ),
    "prose author missing from a statement": (
        "shikama2017",
        lambda d: _au(d, "shikama2017", 2).update(markers=["P2"]),
        "carries no 'P1'",
    ),
    "now with as affiliation": (
        "kim2019",
        lambda d: _aff(d, "kim2019", 2).update(role="affiliation"),
        "present-address cue",
    ),
    "prose field from another statement": (
        "kim2019",
        lambda d: _aff(d, "kim2019", 6).update(locality="Cambridge"),
        "not inside this printed block",
    ),
    "printed marker as prose": ("shikama2017", lambda d: _aff(d, "shikama2017", 0).update(marker="1"), "P<n>"),
    "slots_from_header on a paper with a curator list": (
        "virot2014",
        lambda d: _p(d, "virot2014").update(slots_from_header=True),
        "has an author list",
    ),
    "omitted present-address statement (audit M12)": (
        "kim2019",
        lambda d: (_p(d, "kim2019")["affiliations"].pop(5), _au(d, "kim2019", 4).update(markers=["P5"])),
        "names an author but is not recorded",
    ),
    "omitted pronoun statement (audit M13)": (
        "kim2019",
        lambda d: (
            _p(d, "kim2019")["affiliations"].pop(2),
            _au(d, "kim2019", 2).update(markers=["P2"]),
            _au(d, "kim2019", 5).update(markers=["P2"]),
        ),
        "names an author but is not recorded",
    ),
    "continuation dropped": (
        "jayatilleka2021",
        lambda d: _aff(d, "jayatilleka2021", 2).pop("continued"),
        "D354",
    ),
    "continuation not printed": (
        "jayatilleka2021",
        lambda d: _aff(d, "jayatilleka2021", 2).update(continued="Incorporated"),
        "continuation 'Incorporated' not printed",
    ),
    "slots_from_header with an author list": (
        "billah2018",
        lambda d: _p(d, "billah2018").update(slots_from_header=True),
        "has an author list",
    ),
    "ofc-style locator": ("billah2018", lambda d: _aff(d, "billah2018", 0).update(locator="p.~1 header"), "locator"),
    "dropped contact marker missing": (
        "ashida2017",
        lambda d: _au(d, "ashida2017", 1).pop("dropped_markers"),
        "printed markers differ",
    ),
    "campus not printed": (
        "tran2022",
        lambda d: _aff(d, "tran2022", 1).update(campus="Los Angeles"),
        "campus 'Los Angeles' not inside",
    ),
}


@needs_cache
@pytest.mark.parametrize("name", sorted(CASES))
def test_lit_mutation_is_caught(env: dict[str, Any], tmp_path: Path, name: str) -> None:
    code, mutate, expect = CASES[name]
    errors, _ = _run(env, tmp_path, mutate, only=code)
    assert any(expect in e for e in errors), (name, errors)


@needs_cache
def test_lit_rows(clean_pilot: tuple[list[str], Path]) -> None:
    """Grades, slots and the campus rule in the derived rows."""
    from photonics_atlas.csvio import read_csv

    errors, d = clean_pilot
    assert errors == []
    rows = read_csv(d / "header_rows.csv")
    assert {r["evidence_grade"] for r in rows} == {"A"}
    assert all(r["source_id"].startswith("lit:") and r["locator"].startswith("p.1 ") for r in rows)
    ucsb = [r for r in rows if r["org_name"] == "University of California, Santa Barbara"]
    assert ucsb and all(r["org_ids"] == "org_ucsb" for r in ucsb)
    cmp = read_csv(d / "compare.csv")
    assert {r["outcome"] for r in cmp} == {"recorded"}
    assert len([r for r in cmp if r["source_id"] == "lit:virot2014"]) == 8
    order = {r["source_id"]: r["order_differs"] for r in cmp}
    assert order["lit:kim2019"] == "true" and order["lit:billah2018"] == "false"  # D363
    intel = [r for r in rows if r["source_id"] == "lit:jayatilleka2021" and r["aff_marker"] == "P3"]
    assert intel and all(r["org_name"] == "Intel Corporation" and r["locality"] == "Santa Clara" for r in intel)


def test_membership_designations_are_removed() -> None:
    oh = _load()
    t = oh._prep("Ada Example\n, Member, IEEE, Bea Sample, Senior Member, IEEE, Fellow, OSA,\nand Cy Test", False)
    assert "Member" not in t and "IEEE" not in t and "OSA" not in t
    t2 = oh._prep("Cy Test, Senior Member, IEEE, Fellow OSA. Dee Rest, Member IEEE", False)  # D364: no comma
    assert "Fellow" not in t2 and "OSA" not in t2 and "Member" not in t2
    assert "Ada Example" in t and "Bea Sample" in t and "Cy Test" in t


@needs_cache
def test_lit_author_lists(env: dict[str, Any]) -> None:
    meta = env["meta"]
    assert len(meta["billah2018"].authors) == 13
    assert len(meta["virot2014"].authors) == 8  # not in merged.jsonl: curator_adds.jsonl (D362)


@needs_cache
def test_slots_from_header_without_any_list(env: dict[str, Any], tmp_path: Path) -> None:
    """D352 stays for a paper with no author list in either file."""
    oh = env["oh"]
    meta = dict(env["meta"])
    meta["virot2014"] = oh.LitPaper("virot2014", [])
    errors, _ = _run({**env, "meta": meta}, tmp_path, None, only="virot2014")
    assert any("set slots_from_header" in e for e in errors), errors
    errors, _ = _run(
        {**env, "meta": meta},
        tmp_path / "b",
        lambda d: _p(d, "virot2014").update(slots_from_header=True),
        only="virot2014",
    )
    assert errors == [], errors


LIT = PILOT.parent
needs_batches = pytest.mark.skipif(not (LIT / "lit_h04" / "headers.yaml").exists(), reason="lit batches not extracted")

# D366-D369: (batch, paper, mutation or None = the committed record must be clean, expected error fragment)
D366: dict[str, tuple[str, str, Mut | None, str]] = {
    "cut: period after a name is no boundary (clean)": ("lit_h01", "elsaeed2024", None, ""),
    "cut: name before the period must carry the block": (
        "lit_h01",
        "elsaeed2024",
        lambda d: _au(d, "elsaeed2024", 15).update(markers=["P3"]),
        "carries no 'P2'",
    ),
    "structured more_orgs: wrong city": (
        "lit_h01",
        "elsaeed2024",
        lambda d: _aff(d, "elsaeed2024", 0)["more_orgs"][0].update(locality="Brussels"),
        "more_orgs locality 'Brussels' not inside",
    ),
    "clauses (clean)": ("lit_h03", "qi2024", None, ""),
    "postal box between unit and org (clean, D410)": ("lit_h10", "vandekerckhove2025", None, ""),
    "postal box token without a printed box code (D410)": (
        "lit_h10",
        "vandekerckhove2025",
        lambda d: _aff(d, "vandekerckhove2025", 2).pop("skip_between"),
        "D246",
    ),
    "body text 'and with' after the statement sentence (clean)": ("lit_h11", "zhang2023d", None, ""),
    "omitted clause is caught": (
        "lit_h03",
        "qi2024",
        lambda d: (_p(d, "qi2024")["affiliations"].pop(7), _au(d, "qi2024", 9).update(markers=["P6", "P7"])),
        "names an author but is not recorded",
    ),
    "clause recorded as a statement": (
        "lit_h03",
        "qi2024",
        lambda d: _aff(d, "qi2024", 1).pop("clause"),
        "D354",
    ),
    "skip_prefix (clean)": ("lit_h02", "jahed2022", None, ""),
    "skip_prefix missing": ("lit_h02", "jahed2022", lambda d: _aff(d, "jahed2022", 2).pop("skip_prefix"), "D354"),
    "skip_prefix not printed": (
        "lit_h02",
        "jahed2022",
        lambda d: _aff(d, "jahed2022", 2).update(skip_prefix="Western Gateway Building"),
        "D354",
    ),
    "glued present-address letter (clean)": ("lit_h02", "koninck2025", None, ""),
    "glued present-address letter as affiliation": (
        "lit_h02",
        "koninck2025",
        lambda d: _aff(d, "koninck2025", 3).update(role="affiliation"),
        "present-address cue",
    ),
    "per_author (clean)": ("lit_h02", "liang2025", None, ""),
    "per_author block on the wrong author": (
        "lit_h02",
        "liang2025",
        lambda d: (_au(d, "liang2025", 0).update(markers=["G2"]), _au(d, "liang2025", 1).update(markers=["G1"])),
        "D368",
    ),
    "grouped (clean)": ("lit_h03", "shamsansari2022", None, ""),
    "grouped author in the wrong group": (
        "lit_h03",
        "shamsansari2022",
        lambda d: _au(d, "shamsansari2022", 14).update(markers=["G3"]),
        "D368",
    ),
    "grouped with two names per org (clean)": ("lit_h02", "mu2026", None, ""),
    "skip_between (clean)": ("lit_h03", "sulway2023", None, ""),
    "skip_between missing": ("lit_h03", "sulway2023", lambda d: _aff(d, "sulway2023", 0).pop("skip_between"), "D246"),
    "skip_between not printed": (
        "lit_h03",
        "sulway2023",
        lambda d: _aff(d, "sulway2023", 0).update(skip_between="Western Gateway Building"),
        "D380",
    ),
    "cover page (clean)": ("lit_h03", "sheng2012", None, ""),
    "cover page searched from page 1": (
        "lit_h03",
        "sheng2012",
        lambda d: [a.update(locator="p.1 header") for a in _p(d, "sheng2012")["affiliations"]],
        "printed markers differ",
    ),
}


@needs_cache
@needs_batches
@pytest.mark.parametrize("name", sorted(D366))
def test_d366(env: dict[str, Any], tmp_path: Path, name: str) -> None:
    batch, code, mutate, expect = D366[name]
    errors, _ = _run(env, tmp_path, mutate, only=code, src=LIT / batch)
    if mutate is None:
        assert errors == [], errors
    else:
        assert any(expect in e for e in errors), (name, errors)


def test_address_scan_lab_name_exemption() -> None:
    """The lab name "2012 Labs" passes the D244 scan; a real postal code + city still fails."""
    oh = _load()

    def hit(text: str) -> bool:
        return any(rx.search(text) for _, rx in oh.ADDRESS_RES)

    assert not hit("Central Research Institute Planning, 2012 Labs")
    assert hit("1012 Lausanne")
    assert hit("2800 Lyngby")


def test_strict_initials() -> None:
    """D369: lit slot matching needs every initial explained by the other name form."""
    oh = _load()
    assert not oh.strict_compatible("Siyuan Yu", "S. F. Yu")
    assert not oh.strict_compatible("M. B. Yu", "Ming Yu")
    assert oh.strict_compatible("S. H. Tao", "Shaohua Tao")
    assert oh.strict_compatible("D. L. Kwong", "Dim-Lee Kwong")
    assert oh.strict_compatible("H.-T. Peng", "Hsuan-Tung Peng")
    assert oh.compatible("Siyuan Yu", "S. F. Yu")  # the OFC rule is unchanged


@needs_cache
def test_show_page_separators(env: dict[str, Any]) -> None:
    t = env["oh"].lit_text("sheng2012", {1, 2}, sep=True)
    assert "----- text.md page 1 -----" in t and "----- text.md page 2 -----" in t


def _readable(d: list[dict[str, Any]], code: str) -> dict[str, Any]:
    """Every author of the paper readable, status ok; returns the paper."""
    p = _p(d, code)
    p["status"] = "ok"
    for a in p["authors"]:
        a.pop("unreadable", None)
    return p


def _add_block(d: list[dict[str, Any]], code: str, at: int, block: dict[str, Any], authors: dict[int, str]) -> None:
    """Record block `block` at position `at` (or replace the block already recorded with its marker, after a
    re-record) and move its marker from `dropped_markers` to `markers`."""
    affs = _p(d, code)["affiliations"]
    old = [k for k, x in enumerate(affs) if x["marker"] == block["marker"]]
    if old:
        affs[old[0]] = {"basis": "printed", **block}
    else:
        affs.insert(at, {"basis": "printed", **block})
    for i, mk in authors.items():
        a = _au(d, code, i)
        a["dropped_markers"] = [x for x in a.get("dropped_markers", []) if x["marker"] != mk]
        if not a["dropped_markers"]:
            a.pop("dropped_markers")
        if mk not in a["markers"]:
            a["markers"] = [*a["markers"], mk]


_KIT = {"marker": "*", "org": "Karlsruhe Institute of Technology", "unit": "Institute of Nanotechnology"}
_KIT |= {"locality": "Karlsruhe", "country": "DE", "role": "present_address"}
_UCD = {
    "marker": "2",
    "org": "University of California",
    "campus": "Davis",
    "unit": "Electrical and Computer Engineering",
}
_UCD |= {"locality": "Davis", "country": "US"}
_ASML = {"marker": "2", "org": "ASML", "locality": "Veldhoven", "country": "NL", "role": "present_address"}

# 2026-12-01 checker gaps (audits lit_h78-lit_h83): (batch, paper, mutation, expected error fragment; "" = clean)
GAPS: dict[str, tuple[str, str, Mut, str]] = {
    "bullet-led prose statements (shacham2008, h83 SH1)": (
        "lit_h83",
        "shacham2008",
        lambda d: _readable(d, "shacham2008"),
        "",
    ),
    "bullet-led prose statements, authors swapped": (
        "lit_h83",
        "shacham2008",
        lambda d: (
            _readable(d, "shacham2008"),
            _au(d, "shacham2008", 0).update(markers=["P2"]),
            _au(d, "shacham2008", 1).update(markers=["P1"]),
        ),
        "is not named in the statement subject",
    ),
    "Current address on a symbol marker (pernice2012b, h81 PE1, D442)": (
        "lit_h81",
        "pernice2012b",
        lambda d: _add_block(d, "pernice2012b", 1, _KIT, {0: "*"}),
        "",
    ),
    "Current address recorded as affiliation (D442)": (
        "lit_h81",
        "pernice2012b",
        lambda d: _add_block(d, "pernice2012b", 1, {**_KIT, "role": "affiliation"}, {0: "*"}),
        "present-address cue",
    ),
    "Present affiliation is with (zhang2025c, D442)": (
        "lit_h21",
        "zhang2025c",
        lambda d: _add_block(d, "zhang2025c", 1, _ASML, {1: "2"}),
        "",
    ),
    "Also at cue (dory2019, h83 DO1)": (
        "lit_h83",
        "dory2019",
        lambda d: _add_block(d, "dory2019", 1, _UCD, {9: "2"}),
        "",
    ),
    "Also at is never a present-address cue": (
        "lit_h83",
        "dory2019",
        lambda d: _add_block(d, "dory2019", 1, {**_UCD, "role": "present_address"}, {9: "2"}),
        "lacks a present-address cue",
    ),
    "more_orgs country in its own segment (clean)": ("lit_h83", "kues2019", lambda d: None, ""),
    "more_orgs country from another member's segment (kues2019, h83 KU4)": (
        "lit_h83",
        "kues2019",
        lambda d: _aff(d, "kues2019", 6)["more_orgs"][1].update(country="CN"),
        "more_orgs country 'CN' is not printed",
    ),
    "guest-editor footnote as a block (agrell2016, h80 AG8)": (
        "lit_h80",
        "agrell2016",
        lambda d: _add_block(
            d,
            "agrell2016",
            17,
            {"marker": "18", "org": "Guest editors of the roadmap", "locator": "p.2 header"},
            {0: "18", 1: "18"},
        ),
        "status footnote",
    ),
    "curly apostrophe matches without an explicit slot (zhang2018, h79 ZH1)": (
        "lit_h79",
        "zhang2018",
        lambda d: _au(d, "zhang2018", 2).pop("slot"),
        "",
    ),
    "last author: printed markers without a block (wu2018b, h78 WU3)": (
        "lit_h78",
        "wu2018b",
        lambda d: (_readable(d, "wu2018b"), _au(d, "wu2018b", 7).update(markers=["1", "2", "4"])),
        "point to no recorded block",
    ),
    "last author: committed partial record (clean)": ("lit_h78", "wu2018b", lambda d: None, ""),
}


@needs_cache
@needs_batches
@pytest.mark.parametrize("name", sorted(GAPS))
def test_checker_gaps_2026_12(env: dict[str, Any], tmp_path: Path, name: str) -> None:
    batch, code, mutate, expect = GAPS[name]
    errors, _ = _run(env, tmp_path, mutate, only=code, src=LIT / batch)
    if not expect:
        assert errors == [], errors
    else:
        assert any(expect in e for e in errors), (name, errors)


def test_bullet_is_a_statement_boundary() -> None:
    """lit_h83: a line-start bullet (extracted as "." or a bullet sign) ends the previous text; the subject is the
    name after it."""
    oh = _load()
    for bullet in (".", "\u2022"):
        t = f"IEEE TRANSACTIONS ON COMPUTERS, VOL. 57\nSEPTEMBER 2008\n{bullet} A. Shacham is with Aprius Inc."
        n, idx = oh._norm_map(t)
        subject, names = oh._subject(t, idx, n.index("iswith"))
        assert subject == "A. Shacham" and names == ["A. Shacham"], (bullet, subject)


def test_curly_apostrophe_names() -> None:
    oh = _load()
    assert oh.compatible("James O\u2019Callaghan", "James R. O'Callaghan")
    assert oh.strict_compatible("Peter O\u2019Brien", "Peter A. O'Brien")
    assert not oh.compatible("James O\u2019Callaghan", "Peter A. O'Brien")


def test_more_orgs_segment_after_own_name() -> None:
    """Review fix: another member's org printed inside this member's own name is not a segment boundary."""
    oh = _load()
    text = (
        "1 Department of Physics, University of Tokyo, Tokyo, Japan; University of Chinese Academy of Sciences, "
        "Beijing, China; Chinese Academy of Sciences, Shanghai, China"
    )
    ucas = {"org": "University of Chinese Academy of Sciences", "locality": "Beijing", "country": "CN"}

    def errs(cas_country: str) -> list[str]:
        cas = {"org": "Chinese Academy of Sciences", "locality": "Shanghai", "country": cas_country}
        b = oh.AffIn.model_validate(
            {"marker": "1", "basis": "printed", "org": "University of Tokyo", "unit": "Department of Physics"}
            | {"locality": "Tokyo", "country": "JP", "more_orgs": [ucas, cas]}
        )
        out: list[str] = []
        oh._window_checks(b, oh._norm_map(oh._prep(text, False))[0], oh._words(text), "t", out)
        return out

    assert errs("CN") == []
    assert any("more_orgs country 'JP'" in e for e in errs("JP"))


def test_plural_present_address_cues() -> None:
    oh = _load()
    for cue in ("presentaddresses", "currentaddresses", "currentaffiliations", "currentaddress"):
        assert re.fullmatch(oh.CUE_OPT, cue), cue
    text = "Present addresses: IBM T. J. Watson Research Center, Yorktown Heights, USA"

    def errs(role: str) -> list[str]:
        b = oh.AffIn.model_validate(
            {"marker": "#", "basis": "printed", "org": "IBM T. J. Watson Research Center"}
            | {"locality": "Yorktown Heights", "country": "US", "role": role}
        )
        out: list[str] = []
        oh._window_checks(b, oh._norm_map(oh._prep(text, False))[0], oh._words(text), "t", out)
        return out

    assert errs("present_address") == []
    assert any("present-address cue" in e for e in errs("affiliation"))


def test_last_author_run_ends_at_next_word() -> None:
    """Review fix: text after the last author's markers on the same line is not read as markers."""
    oh = _load()
    p = oh.PaperIn.model_validate(
        {
            "source_id": "lit:x",
            "status": "ok",
            "affiliations": [{"marker": m, "basis": "printed", "org": f"Org {m}"} for m in ("1", "2")],
            "authors": [{"name": "Bob Jones", "markers": ["1", "2"]}],
        }
    )
    au = p.authors[0]

    def unknown(t: str) -> list[str]:
        return oh._last_run_unknown(p, au, t, len("Bob Jones"), frozenset())  # type: ignore[no-any-return]

    assert unknown("Bob Jones1,2 3M Company, Saint Paul") == []
    assert unknown("Bob Jones1,2 0000-0002-1825-0097") == []
    assert unknown("Bob Jones1, 2\nOrg 1") == []
    assert unknown("Bob Jones1,2,5\n1 Org 1") == ["5"]


def test_more_orgs_segment_own_repeat() -> None:
    """A member's own org printed again after its name (site "CEA Grenoble") does not end its segment."""
    oh = _load()
    text = "1 Univ. Grenoble Alpes, CEA, LETI, Minatec Campus, CEA Grenoble, Grenoble, France"
    b = oh.AffIn.model_validate(
        {"marker": "1", "basis": "printed", "org": "Univ. Grenoble Alpes", "locality": "Grenoble", "country": "FR"}
        | {"more_orgs": [{"org": "CEA", "unit": "LETI", "locality": "Grenoble", "country": "FR"}]}
    )
    out: list[str] = []
    oh._window_checks(b, oh._norm_map(oh._prep(text, False))[0], oh._words(text), "t", out)
    assert out == []


def test_pronoun_after_place_period() -> None:
    """lit_h86 / lit_h87: "X was with <org>, Los Angeles, California. He is now with ..." links He to X's statement
    for recorded blocks; the "F. Ferraro. Y. Ban" subject-name period is unchanged."""
    oh = _load()

    def subj(t: str, end: bool, verb: str = "iswith") -> tuple[str, list[str]]:
        n, idx = oh._norm_map(t)
        return oh._subject(t, idx, n.rindex(verb), pronoun_end=end)  # type: ignore[no-any-return]

    t = "L. R. Dalton was with the Department of Chemistry, University of Southern\nCalifornia. He is now with"
    t = t.replace("is now with", "is with")
    assert subj(t, True)[0] == "He"
    assert subj(t, False)[0] != "He"  # the default (pronoun_end off) keeps the old reading
    t2 = "Foo is with Bar Inc. (e-mail: x).\nA. Bee, F. Ferraro. Y. Ban are with"
    assert subj(t2, True, "arewith")[1] == ["A. Bee", "F. Ferraro", "Y. Ban"]


PRONOUN: dict[str, tuple[str, str, Mut, str]] = {
    "rabiei2002 He is now with recorded on Dalton (clean)": ("lit_h86", "rabiei2002", lambda d: None, ""),
    "rabiei2002 He statement on the wrong author": (
        "lit_h86",
        "rabiei2002",
        lambda d: (
            _au(d, "rabiei2002", 3).update(markers=["P3"]),
            _au(d, "rabiei2002", 2).update(markers=["P2", "P4"]),
        ),
        "is not named in the statement subject",
    ),
    "piels2013 committed record (clean)": ("lit_h87", "piels2013", lambda d: None, ""),
    "piels2013 omitted She is now with (D361 coverage)": (
        "lit_h87",
        "piels2013",
        lambda d: (
            _p(d, "piels2013")["affiliations"].pop(1),
            _au(d, "piels2013", 0).update(markers=["P1"]),
        ),
        "names an author but is not recorded",
    ),
    "rabiei2002 omitted He is now with (D361 coverage)": (
        "lit_h86",
        "rabiei2002",
        lambda d: (
            _p(d, "rabiei2002")["affiliations"].pop(3),
            _au(d, "rabiei2002", 3).update(markers=["P3"]),
        ),
        "names an author but is not recorded",
    ),
}


@needs_cache
@needs_batches
@pytest.mark.parametrize("name", sorted(PRONOUN))
def test_pronoun_statements(env: dict[str, Any], tmp_path: Path, name: str) -> None:
    batch, code, mutate, expect = PRONOUN[name]
    errors, _ = _run(env, tmp_path, mutate, only=code, src=LIT / batch)
    if not expect:
        assert errors == [], errors
    else:
        assert any(expect in e for e in errors), (name, errors)
