# DevLog-037: offload of older cached papers to backup storage

Created 2026-12-14. No decision range reserved.

## Request (2026-12-14, Wentao)

Back up the older cached papers and log it here at a high level.

## What was done

- The working disk ran full during the text extraction of bench day 231 (DevLog-007): 30 papers extracted, 36 failed.
- Older cached papers (retrieved before 2026-12-01, 2043 papers) were copied in full (PDF, text, figures, metadata) to
  private backup storage and verified there by sha256, file by file.
- After verification the local page renders and figure images of these papers were removed. Kept locally for every
  paper: `source.pdf`, `text.md`, `source.json`, `figures/figures.json`.
- Local figures were kept for papers that code, config, the chip layouts or the history milestones refer to, for the
  next two layout candidates, and for everything retrieved in December.

| Batch | Papers | Files copied and verified | Figure files removed locally |
|---|---|---|---|
| Retrieved up to 2026-10-31 | 480 | 9931 (5.7 GB) | 7418 (3.6 GB) |
| Retrieved in 2026-11 | 1563 | 32668 (19.1 GB) | 24711 (13.0 GB) |
| Total | 2043 | 42599 (24.8 GB) | 32129 (16.6 GB) |

Finished 2026-12-15: every copied file matched by sha256; a check after the removal found only the listed figure images gone,
no PDF, text or metadata file. Free space on the working disk went from under 1 GB to 16 GB.

## For the next agent

- A paper without `figures/*.png` is not broken: it was offloaded. Rebuild its figures from the local PDF with
  `uv run python scripts/lit_extract.py --paper-ids <id> --force` (this also rewrites `text.md` and the extraction
  fields of `source.json`: check `git diff` afterwards). Test on one offloaded paper: all 11 images byte-identical.
- For papers with OCR text (an `ocr_on` date in `source.json`) do not use `--force`: it would replace the OCR text;
  restore their figures from the backup instead.
- `source.pdf` and `text.md` must stay: the fetchers and `lit_extract.py --pending` use them to tell what is cached.
