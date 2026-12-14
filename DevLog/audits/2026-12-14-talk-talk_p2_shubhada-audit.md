# Audit: talk_p2_shubhada (2026-12-14)

Talk `repp2026_3_1_shubhada`: Sahasrabudhe and Tandon (QuRIuS), "Resilient Semiconductors", IEEE REPP 2026, 27 slides, mixed route. One fresh-context auditor checked every row against text.md and the slide PNGs, using 400-500 dpi renders that were deleted afterwards. The auditor did not edit the repo.

**Counts:**

| Verdict | Rows |
|---|---|
| ok | 3: f03, f06, f07 |
| imprecise | 3: f01, f04, f05 |
| wrong | 1: f08 (family) |
| removed | 1: f02 |
| misses added | 0 |

The audited batch holds 7 findings and 5 citations and merged with 0 errors.

## Changes

- **f01:** "speaker's" -> "speakers'" (two speakers).
- **f02:** removed. "Photonics" is one tag among 16 on slide 11, with no optical claim.
- **f04:** pipeline word "relayed" removed from the statement; laser placement checked on a 500 dpi render.
- **f05:** linked to r02, the source of its chart, the same figure-source link as f06-f08. Notes no longer use pipeline wording.
- **f06:** notes no longer use pipeline wording.
- **f08:** families fiber_chip_coupler;laser -> fiber_interface;laser. The fiber array unit and the detachable connector are fiber_interface subtypes. Wording corrected to "fiber array units".
- **r02, r04:** `printed` trimmed to a short attribution (the full titles ran to 14 and 13 words); the notes keep a paraphrase for the resolver.

## Coordinator rulings (D1553)

1. **f02 removed.**
2. **"4 dB (Substrate)" on slide 16 stays in notes.** The slide does not define it.
3. **Figure-source convention** (added to the skill):
   - When a speaker_statement row is illustrated by a figure credited to another source, `citation_id` links that source and `cited` stays empty.
   - The row is not relayed, because the claim is the speakers' own.
