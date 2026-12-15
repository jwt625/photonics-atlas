"""Cache conference talk slide PDFs as corpus `talk` (DevLog-034 D1540-D1546).

Per PDF in --inbox (the owner's download folder, read only), into references/talk/<talk_id>/ (git-ignored except
source.json), talk_id = <event>_<file stem slug> (e.g. repp2026_3_2_cllou):
  source.pdf               copy of the PDF (skipped when the same sha256 is already there)
  text.md                  YAML header + one block per slide, "<!-- p.N slide M -->" markers (D1541)
  slides/slide_MM.png      150 dpi render of each slide frame (local reading copy, never published)
  source.json              talk_id, file, file_url, sha256, bytes, pages, layout, slides, empty / low-text slides,
                           retrieved_on (PDF mtime), extracted_on
Layouts: 2-up portrait handouts (two slide frames per page, header / footer outside the frames are dropped) and
1-up pages (one slide per page). Slide M on a 2-up page N is 2N-1 (top) or 2N (bottom), so an empty frame never
shifts later locators; `slides` = highest index with a frame or text.

Usage: uv run python scripts/talk_extract.py --inbox DIR --event repp2026 --url-base URL [--only stem,..]
       [--strip-prefix REPP-] [--force] [--dry-run]
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

import pymupdf

from photonics_atlas.paths import ROOT
from photonics_atlas.runlog import RunLog

fitz: Any = pymupdf
TALKS = ROOT / "references" / "talk"
DPI = 150
LOW_TEXT = 40  # characters: a slide below this is flagged (picture-only slide)


def talk_id(event: str, stem: str, strip: str = "") -> str:
    if strip and stem.lower().startswith(strip.lower()):
        stem = stem[len(strip) :]
        stem = re.sub(r"^(\d+)(?=[A-Za-z])", r"\1_", stem)  # REPP18Bhattacharya -> 18_bhattacharya
    return f"{event}_" + re.sub(r"[^a-z0-9]+", "_", stem.lower()).strip("_")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def frames(page: Any) -> list[Any]:
    """Slide frame rectangles of a page, top to bottom. 1-up pages (landscape): the page. 2-up portrait handouts: the
    largest drawn rectangle in each half; when none qualifies (slide filled by a picture, or a narrower handout frame),
    the largest drawn or clip rectangle wider than half the page. A half without either is None (treated as empty by
    the caller, which warns when that half still holds text)."""
    r = page.rect
    if r.width > r.height:
        return [r]

    def pick(rects: list[Any], y0: float, min_width: float) -> Any:
        half = fitz.Rect(0, y0, r.width, y0 + r.height / 2)
        cands = [
            q
            for q in rects
            if q.width > min_width * r.width
            and 0.2 * r.height < q.height < 0.5 * r.height
            and half.contains(fitz.Point((q.x0 + q.x1) / 2, (q.y0 + q.y1) / 2))
        ]
        return max(cands, key=lambda q: q.width * q.height, default=None)

    tops = (0, r.height / 2)
    drawn = [d["rect"] for d in page.get_drawings()]
    out = [pick(drawn, y0, 0.6) for y0 in tops]
    if None in out:
        clips = [d["scissor"] for d in page.get_drawings(extended=True) if d["type"] == "clip"]
        out = [pick(drawn + clips, y0, 0.5) if f is None else f for f, y0 in zip(out, tops, strict=True)]
    return out


def slide_text(page: Any, frame: Any) -> str:
    blocks = [b for b in page.get_text("blocks") if b[6] == 0]
    inside = [b for b in blocks if frame.contains(fitz.Point((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))]
    inside.sort(key=lambda b: (round(b[1] / 4), b[0]))
    return "\n".join(b[4].strip() for b in inside if b[4].strip())


def extract(pdf: Path, tid: str, url: str, out: Path, log: RunLog, dry: bool) -> dict[str, Any]:
    doc = fitz.open(pdf)
    blocks: list[str] = []
    empty: list[int] = []
    low: list[int] = []
    last = 0
    layout = "1up" if doc[0].rect.width > doc[0].rect.height else "2up"
    if not dry:
        (out / "slides").mkdir(parents=True, exist_ok=True)
    for pno, page in enumerate(doc, start=1):
        fr = frames(page)
        for k, f in enumerate(fr):
            m = (pno - 1) * len(fr) + k + 1 if layout == "2up" else pno
            if f is None:
                empty.append(m)
                r = page.rect
                half = fitz.Rect(0, k * r.height / 2, r.width, (k + 1) * r.height / 2)
                if slide_text(page, half).strip():
                    log.info(f"WARN {tid} p.{pno} slide {m}: no drawn frame but the half holds text; check the page")
                continue
            txt = slide_text(page, f)
            last = m
            if len(txt) < LOW_TEXT:
                low.append(m)
            blocks.append(f"<!-- p.{pno} slide {m} -->\n{txt}\n")
            if not dry:
                pix = page.get_pixmap(dpi=DPI, clip=f)
                pix.save(out / "slides" / f"slide_{m:02d}.png")
    head = {
        "talk_id": tid,
        "file": pdf.name,
        "file_url": url,
        "pages": doc.page_count,
        "layout": layout,
        "slides": last,
    }
    text = "---\n" + "".join(f"{k}: {v}\n" for k, v in head.items()) + "---\n\n" + "\n".join(blocks)
    if not dry:
        (out / "text.md").write_text(text)
    log.event("extract", "ok", talk_id=tid, pages=doc.page_count, slides=last, empty=empty, low_text=low)
    return {**head, "empty_slides": empty, "low_text_slides": low, "text_chars": len(text)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inbox", required=True, type=Path, help="folder with the downloaded PDFs (read only)")
    ap.add_argument("--event", required=True, help="event slug, e.g. repp2026")
    ap.add_argument("--url-base", required=True, help="public folder URL the PDFs were downloaded from")
    ap.add_argument("--only", default="", help="comma-separated file stems")
    ap.add_argument("--strip-prefix", default="", help="file stem prefix left out of the talk id, e.g. REPP-")
    ap.add_argument("--force", action="store_true", help="re-extract talks that already have text.md")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    only = {s for s in args.only.split(",") if s}
    pdfs = sorted(p for p in args.inbox.glob("*.pdf") if not only or p.stem in only)
    if not pdfs:
        print("no PDFs matched", file=sys.stderr)
        return 2
    today = dt.date.today().isoformat()
    with RunLog("talk_extract", args.dry_run) as log:
        for pdf in pdfs:
            tid = talk_id(args.event, pdf.stem, args.strip_prefix)
            out = TALKS / tid
            if (out / "text.md").exists() and not args.force:
                log.event("extract", "skip_present", talk_id=tid)
                continue
            digest = sha256(pdf)
            dst = out / "source.pdf"
            if not args.dry_run:
                out.mkdir(parents=True, exist_ok=True)
                if not (dst.exists() and sha256(dst) == digest):
                    shutil.copy2(pdf, dst)
            meta = extract(pdf, tid, args.url_base.rstrip("/") + "/" + pdf.name, out, log, args.dry_run)
            meta |= {
                "sha256": digest,
                "bytes": pdf.stat().st_size,
                "retrieved_on": dt.datetime.fromtimestamp(pdf.stat().st_mtime, dt.UTC).isoformat(timespec="seconds"),
                "extracted_on": today,
                "access": "public_web",
                "redistribution": "restricted_local_only",
            }
            if not args.dry_run:
                (out / "source.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
            log.info(
                f"{tid}: {meta['pages']} pages, {meta['slides']} slides ({meta['layout']}), "
                f"empty {meta['empty_slides']}, low text {meta['low_text_slides']}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
