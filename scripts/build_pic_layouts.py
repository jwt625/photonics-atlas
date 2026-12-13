"""Build the Chips tab view (DevLog-024 stream A): app/static/data/pic_layouts.json.

Reads every `pic_layouts/chips/*/chip.yaml` (schema: pic_layouts/SCHEMA.md) and its `scorecard.yaml` if present (rubric:
pic_layouts/SCORECARD.md; served without its internal `basis`), validates them, checks that its images exist
in `app/static/pic_layouts/<slug>/` and that `paper_id` names a registered source, lists the atlas components distilled
from that paper (for `/components#<component_id>` links) and writes one JSON for the app. Inputs are read only.

Usage: uv run python scripts/build_pic_layouts.py [--check]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Annotated, Any

import yaml
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, ValidationError, field_validator, model_validator

from photonics_atlas.csvio import read_csv
from photonics_atlas.paths import ROOT

sys.path.insert(0, str(ROOT))
from pic_layouts.harness import scorecard  # noqa: E402

CHIPS = ROOT / "pic_layouts" / "chips"
STATIC = ROOT / "app" / "static"
IMAGES = STATIC / "pic_layouts"
OUT = STATIC / "data" / "pic_layouts.json"
SOURCES = ROOT / "data" / "registry" / "sources.csv"
COMPONENTS = ROOT / "data" / "components" / "components.csv"

Text = Annotated[str, Field(min_length=1)]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class Citation(Strict):
    text: Text
    short: Text
    doi: str | None = None
    url: HttpUrl | None = None
    year: int | None = Field(default=None, ge=1800, le=2100)


class Source(Strict):
    label: Text
    url: HttpUrl | None = None
    note: str | None = None


class Counts(Strict):
    cells: int | None = Field(default=None, ge=0)
    components: int | None = Field(default=None, ge=0)
    connections: int | None = Field(default=None, ge=0)


class Files(Strict):
    gds: HttpUrl
    lvs: HttpUrl | None = None
    lyp: HttpUrl | None = None


class Micrograph(Strict):
    path: Text
    credit: Text
    url: HttpUrl | None = None
    locator: str | None = None
    license: str | None = None


class Chip(Strict):
    slug: Annotated[str, Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")]
    name: Text
    citation: Citation | None = None
    source: Source | None = None
    paper_id: str | None = None
    platform: str | None = None
    die_um: tuple[float, float] | None = None
    die_note: str | None = None
    scale_um_per_px: float | None = Field(default=None, gt=0)
    scale_note: str | None = None
    counts: Counts | None = None
    license: Text
    attribution: Text
    files: Files
    preview: Text
    micrograph: Micrograph | None = None
    gdsjam_example_id: str | None = None
    date: dt.date

    @field_validator("files")
    @classmethod
    def https_only(cls, v: Files) -> Files:
        for u in (v.gds, v.lvs, v.lyp):
            if u is not None and u.scheme != "https":
                raise ValueError(f"not https: {u}")
        return v

    @model_validator(mode="after")
    def cited(self) -> Chip:
        if self.citation is None and self.source is None:
            raise ValueError("citation or source is required")
        return self


def load_chip(path: Path) -> Chip:
    with path.open(encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    chip = Chip.model_validate(raw)
    if chip.slug != path.parent.name:
        raise ValueError(f"slug {chip.slug!r} != folder {path.parent.name!r}")
    files = [chip.preview] + ([chip.micrograph.path] if chip.micrograph else [])
    for name in files:
        if "/" in name or not (IMAGES / chip.slug / name).is_file():
            raise ValueError(f"missing image app/static/pic_layouts/{chip.slug}/{name}")
    return chip


def image_size(path: Path) -> tuple[int, int]:
    """Pixel size of a PNG or baseline / progressive JPEG, from its header (the page fits the image before it loads)."""
    b = path.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    if b[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(b):
            if b[i] != 0xFF:
                i += 1
                continue
            marker = b[i + 1]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            seg = int.from_bytes(b[i + 2 : i + 4], "big")
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(b[i + 7 : i + 9], "big"), int.from_bytes(b[i + 5 : i + 7], "big")
            i += 2 + seg
    raise ValueError(f"not a PNG or JPEG with a frame header: {path.name}")


def paper_components(paper_id: str) -> list[dict[str, str]]:
    """Atlas components distilled from the paper, in table order (id for the link, label for the text)."""
    if paper_id not in {s["source_id"] for s in read_csv(SOURCES)}:
        raise ValueError(f"paper_id {paper_id!r} is not in data/registry/sources.csv")
    return [{"id": c["component_id"], "label": c["label"]} for c in read_csv(COMPONENTS) if c["source_id"] == paper_id]


def to_view(chip: Chip) -> dict[str, Any]:
    """App record: URLs as strings, image paths relative to static/, no internal ids except component link targets."""
    d = chip.model_dump(mode="json", exclude_none=True, exclude={"paper_id"})
    # "license" is a pipeline key of the served-data gate (tests/test_views.py): served as "rights"
    d["rights"] = d.pop("license")
    d["preview"] = f"pic_layouts/{chip.slug}/{chip.preview}"
    d["preview_px"] = image_size(IMAGES / chip.slug / chip.preview)
    if chip.micrograph:
        d["micrograph"]["path"] = f"pic_layouts/{chip.slug}/{chip.micrograph.path}"
        d["micrograph"]["px"] = image_size(IMAGES / chip.slug / chip.micrograph.path)
        if "license" in d["micrograph"]:
            d["micrograph"]["rights"] = d["micrograph"].pop("license")
    if chip.paper_id:
        d["components"] = paper_components(chip.paper_id)
    sc = scorecard.load(CHIPS / chip.slug)
    if sc is not None:
        d["scorecard"] = scorecard.view(sc)
    return d


def build() -> list[dict[str, Any]]:
    paths = sorted(CHIPS.glob("*/chip.yaml"))
    errors: list[str] = []
    chips: list[Chip] = []
    for p in paths:
        try:
            chips.append(load_chip(p))
        except (ValidationError, ValueError) as e:
            errors.append(f"{p.relative_to(ROOT)}: {e}")
    if errors:
        raise SystemExit("\n".join(errors))
    # newest reconstruction first, the order of the list and its default selection
    chips.sort(key=lambda c: c.slug)
    chips.sort(key=lambda c: c.date, reverse=True)
    return [to_view(c) for c in chips]


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Build app/static/data/pic_layouts.json from pic_layouts/chips/*/chip.yaml"
    )
    ap.add_argument("--check", action="store_true", help="validate only, write nothing")
    args = ap.parse_args()
    chips = build()
    if args.check:
        print(f"{len(chips)} chips valid")
        return 0
    OUT.write_text(json.dumps({"chips": chips}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(chips)} chips")
    return 0


if __name__ == "__main__":
    sys.exit(main())
