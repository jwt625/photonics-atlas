"""Chip-specific negative tests of the layout checks: each case breaks one thing on a copy and expects the named check
class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is caught;
logs stay). Each case runs only its check class (`--only`), so the suite takes minutes, not the full 2 min per case.

    shift    spiral_k081 (row 5) moved 0.5 um         -> ports (4 unmated port ends: the spiral and its two routes)
    overlap  spiral_k081 moved 70 um onto its neighbour -> wg (overlap between spiral_k081 and spiral_k082)
    allow    output allowlist removed (config copy)     -> ports (51 unmated output waveguide ends at the PD sites)
    radius   minimum radius raised to 6.5 um            -> bends (6 um route bends below the minimum)
Run from the repository root:
    uv run python -m pic_layouts.chips.murakowski2024-si-awg.neg_tests [--gds PATH] [--out DIR] [--keep] [--tags shift]
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from pic_layouts.harness.negtest import Case, cli

CHIP = Path(__file__).resolve().parent


def drop_output_allow(cfg: dict[str, Any]) -> None:
    cfg["ports"]["optical_open_allow"] = [e for e in cfg["ports"]["optical_open_allow"] if "wg_pd" not in e["pattern"]]


CASES = [
    Case("shift", "ports", "spiral_k081 moved 0.5 um", lambda v: v.move("row05", "spiral_k081", 0.5)),
    Case("overlap", "wg", "spiral_k081 moved 70 um onto spiral_k082", lambda v: v.move("row05", "spiral_k081", 70.0)),
    Case("allow", "ports", "output allowlist removed", None, config=("checks.yaml", drop_output_allow)),
    Case("radius", "bends", "minimum radius 6.5 um", None, extra=["--min-radius", "6.5"]),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
