"""Conference talk tables and their view (DevLog-034): schema in step with the component classes, the served view in
plain words (no internal ids, no corpus prefixes in text), slide locators turned into slide numbers and PDF page links."""

from __future__ import annotations

import importlib.util
import json
import re
from types import ModuleType
from typing import Any

import pymupdf

from photonics_atlas.csvio import read_csv
from photonics_atlas.paths import ROOT
from photonics_atlas.rules_talks import _families_in_sync

fitz: Any = pymupdf
TALKS = ROOT / "data" / "talks"


def _script(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _views() -> ModuleType:
    return _script("build_views")


def test_handout_frames() -> None:
    # page 1: a wide drawn frame, then a half with only a page number; page 2: a narrow drawn frame (59 % of the page
    # width), then a slide without a drawn frame that only its clip rectangle bounds
    doc = fitz.open()
    doc.new_page(width=612, height=792)
    doc.new_page(width=612, height=792)
    one, two = doc[0], doc[1]
    one.draw_rect((72, 90, 540, 353))
    one.insert_text((560, 760), "1")
    two.draw_rect((126, 89, 486, 359))
    two.insert_text((200, 600), "x")
    doc.update_stream(two.get_contents()[-1], b"q 72 100 468 263 re W n 0 0 1 rg 200 200 90 90 re f Q")
    frames = _script("talk_extract").frames
    assert [f and tuple(round(v) for v in f) for f in frames(one)] == [(72, 90, 540, 353), None]
    assert [tuple(round(v) for v in f) for f in frames(two)] == [(126, 89, 486, 359), (72, 429, 540, 692)]


def test_families_match_component_classes() -> None:
    assert _families_in_sync() == []


def test_talk_rows_point_at_their_sources() -> None:
    src = {r["source_id"]: r for r in read_csv(ROOT / "data" / "registry" / "sources.csv")}
    for t in read_csv(TALKS / "talks.csv"):
        s = src[t["source_id"]]
        assert s["corpus"] == "talk" and s["source_type"] == "slides", t["talk_id"]
        assert s["url"] == t["file_url"], t["talk_id"]


def test_view_plain_words() -> None:
    v = _views().build_talks()
    assert len(v["talks"]) == len(read_csv(TALKS / "talks.csv"))
    text = json.dumps({"talks": v["talks"], "findings": v["findings"]}, ensure_ascii=False, separators=(",", ":"))
    for key in ("source_id", "id", "talk"):  # join keys may carry ids; strip them before the scan
        text = re.sub(rf'"{key}":"[^"]*"', "", text)
    assert not re.search(r"\b(talk|lit|eo|pk):[a-z0-9]", text)
    assert not re.search(r"\b(org_[a-z]|cmp_[a-z]|fd_[a-z]|ref_[a-z]|D1[0-9]{3}\b|DevLog)", text)


def test_view_slide_links() -> None:
    v = _views().build_talks()
    slides = {t["id"]: t["slides"] for t in v["talks"]}
    for f in v["findings"]:
        assert isinstance(f["slide"], int) and 1 <= f["slide"] <= slides[f["talk"]], f["id"]
        # a PDF address carries the page anchor; a deck known only by its web page links that page as it is
        url, _, anchor = f["page_url"].partition("#")
        assert anchor == (f"page={f['page']}" if url.lower().endswith(".pdf") else ""), f["id"]
        assert url, f["id"]


class _Rep:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def _run_rules(findings: list[dict[str, str]], citations: list[dict[str, str]]) -> _Rep:
    from photonics_atlas.rules_talks import rules

    talks = read_csv(TALKS / "talks.csv")
    rep = _Rep()
    tables = {"talks": talks, "talk_findings": findings, "talk_citations": citations}
    rules(tables, {**tables, "sources": read_csv(ROOT / "data" / "registry" / "sources.csv")}, rep)
    return rep


def _lou_finding(**kw: str) -> dict[str, str]:
    base = next(r for r in read_csv(TALKS / "findings.csv") if r["finding_id"] == "fd_repp2026_3_2_cllou-f60")
    return {**base, "citation_id": "", **kw}


def test_rules_slide_page_layout() -> None:
    # CL Lou is a 2-up handout: page 3 holds slides 5 and 6, so "p.3 slide 9" is a typo
    if not (ROOT / "references" / "talk" / "repp2026_3_2_cllou" / "source.json").exists():
        return
    assert not _run_rules([_lou_finding(locator="p.3 slide 6")], []).errors
    errs = _run_rules([_lou_finding(locator="p.3 slide 9")], []).errors
    assert any("deck layout" in e for e in errs), errs


def test_rules_user_text_and_citation_status() -> None:
    bad = _lou_finding(statement="Contact x.y@example.com for the data", notes="see talk_p1 batch")
    errs = _run_rules([bad], []).errors
    assert any("contact data" in e for e in errs) and any("internal token" in e for e in errs), errs
    cit = next(r for r in read_csv(TALKS / "citations.csv") if r["citation_id"].endswith("cllou-r09"))
    assert not _run_rules([], [cit]).errors
    errs = _run_rules([], [{**cit, "doi": "", "url": ""}]).errors
    assert any("resolved needs" in e for e in errs), errs
    errs = _run_rules([], [{**cit, "status": "unresolved"}]).errors
    assert any("unresolved citation carries" in e for e in errs), errs
