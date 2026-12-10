"""Chip runner: the one way to build and verify a chip from the repository root.

    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/<slug> STEP [STEP ...] [--lenient] [--date D]

Steps (in this order for `all`):
    build     import pic_layouts.chips.<slug>.build as a package module (importlib, so relative imports work with a
              hyphenated slug) and call its main() with no arguments (default output); then verify that the GDS
              named in config/lvs.yaml was written by this run and that its top cell is lvs.yaml top_cell
    checks    python -m pic_layouts.harness.checks --chip <chip> <gds>
    lvs       python -m pic_layouts.harness.lvs_export --chip <chip> (strict; --lenient / --date passed on)
    lyp       python -m pic_layouts.harness.lyp --chip <chip>, then the same with --check
    preview   pic_layouts/render_preview.py <gds> <lyp> app/static/pic_layouts/<slug>/<chip.yaml preview> (fit aspect)
    negtests  python -m pic_layouts.chips.<slug>.negtests (pic_layouts/harness/negtest.py cases)
    all       every step above; stops at the first failing step

A chip's build.py exposes `main()` (argparse with defaults; returns None or an exit code) and writes the GDS that
lvs.yaml `gds` names. Each step's output goes to the console and to <chip>/.scratch/run_<step>_<YYYYMMDD-HHMMSS>.log.
Exit status: 0 when every requested step passed, else 1.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib
import io
import subprocess
import sys
import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any, TextIO

import yaml

REPO = Path(__file__).resolve().parents[2]
STEPS = ("build", "checks", "lvs", "lyp", "preview", "negtests")


class Tee(io.TextIOBase):
    def __init__(self, *streams: TextIO) -> None:
        self.streams = streams

    def write(self, s: str) -> int:
        for st in self.streams:
            st.write(s)
            st.flush()
        return len(s)


class Chip:
    def __init__(self, path: Path, module: str | None = None) -> None:
        """module: the chip's package (default pic_layouts.chips.<slug>; tests pass their own)."""
        self.dir = path.resolve()
        if not (self.dir / "config" / "lvs.yaml").is_file():
            raise SystemExit(f"ERROR {path}: no config/lvs.yaml")
        self.slug = self.dir.name
        if module is None and self.dir.parent != REPO / "pic_layouts" / "chips":
            raise SystemExit(f"ERROR {path}: chips live in pic_layouts/chips/<slug>")
        self.module = module or f"pic_layouts.chips.{self.slug}"
        self.lvs: dict[str, Any] = yaml.safe_load((self.dir / "config" / "lvs.yaml").read_text())
        self.gds = self.dir / str(self.lvs["gds"])
        lyp = self.dir / "config" / "lyp.yaml"
        self.lyp = self.dir / str(yaml.safe_load(lyp.read_text())["output"]) if lyp.is_file() else None
        cy = self.dir / "chip.yaml"
        self.preview_name = str((yaml.safe_load(cy.read_text()) or {}).get("preview", "layout.png")) \
            if cy.is_file() else "layout.png"

    def negtests_module(self) -> str | None:
        for n in ("negtests", "neg_tests"):
            if (self.dir / f"{n}.py").is_file():
                return f"{self.module}.{n}"
        return None


def rel(p: Path) -> str:
    return str(p.relative_to(REPO)) if p.is_relative_to(REPO) else str(p)


def top_cell(gds: Path) -> str:
    import klayout.db as kdb

    ly = kdb.Layout()
    ly.read(str(gds))
    tops = [c.name for c in ly.top_cells()]
    if len(tops) != 1:
        raise SystemExit(f"ERROR {gds}: {len(tops)} top cells {tops}")
    return str(tops[0])


def step_build(chip: Chip, a: argparse.Namespace, log: TextIO) -> int:
    t0 = time.time()
    before = chip.gds.stat().st_mtime_ns if chip.gds.is_file() else None
    mod = importlib.import_module(f"{chip.module}.build")
    main: Callable[[], Any] | None = getattr(mod, "main", None)
    if main is None:
        print(f"ERROR {chip.module}.build has no main()", file=log)
        return 1
    argv = sys.argv
    sys.argv = [str(chip.dir / "build.py")]
    try:
        r = main()
    except SystemExit as e:
        r = e.code
    finally:
        sys.argv = argv
    if r not in (None, 0):
        print(f"ERROR build main() returned {r}", file=log)
        return 1
    if not chip.gds.is_file() or chip.gds.stat().st_mtime_ns == before:
        print(f"ERROR build did not write {rel(chip.gds)} (lvs.yaml gds)", file=log)
        return 1
    top = top_cell(chip.gds)
    if top != chip.lvs["top_cell"]:
        print(f"ERROR top cell {top!r} != lvs.yaml top_cell {chip.lvs['top_cell']!r}", file=log)
        return 1
    print(f"build OK: {rel(chip.gds)} top {top} ({time.time() - t0:.1f} s)", file=log)
    return 0


def sub(cmd: Sequence[str], log: TextIO) -> int:
    print("$", " ".join(str(c) for c in cmd), file=log)
    p = subprocess.Popen([sys.executable, *cmd], cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True)
    assert p.stdout is not None
    for line in p.stdout:
        log.write(line)
    return p.wait()


def step_checks(chip: Chip, a: argparse.Namespace, log: TextIO) -> int:
    return sub(["-m", "pic_layouts.harness.checks", "--chip", str(chip.dir), str(chip.gds)], log)


def step_lvs(chip: Chip, a: argparse.Namespace, log: TextIO) -> int:
    extra = (["--lenient"] if a.lenient else []) + (["--date", a.date] if a.date else [])
    return sub(["-m", "pic_layouts.harness.lvs_export", "--chip", str(chip.dir), *extra], log)


def step_lyp(chip: Chip, a: argparse.Namespace, log: TextIO) -> int:
    if chip.lyp is None:
        print("ERROR no config/lyp.yaml", file=log)
        return 1
    base = ["-m", "pic_layouts.harness.lyp", "--chip", str(chip.dir)]
    return sub(base, log) or sub([*base, "--check"], log)


def step_preview(chip: Chip, a: argparse.Namespace, log: TextIO) -> int:
    if chip.lyp is None or not chip.lyp.is_file():
        print("ERROR no .lyp; run the lyp step first", file=log)
        return 1
    out = REPO / "app" / "static" / "pic_layouts" / chip.slug / chip.preview_name
    return sub([str(REPO / "pic_layouts" / "render_preview.py"), str(chip.gds), str(chip.lyp), str(out)], log)


def step_negtests(chip: Chip, a: argparse.Namespace, log: TextIO) -> int:
    m = chip.negtests_module()
    if m is None:
        print("ERROR no negtests.py in the chip folder", file=log)
        return 1
    return sub(["-m", m], log)


RUN: dict[str, Callable[[Chip, argparse.Namespace, TextIO], int]] = {
    "build": step_build, "checks": step_checks, "lvs": step_lvs, "lyp": step_lyp, "preview": step_preview,
    "negtests": step_negtests}


def main(argv: Sequence[str] | None = None, module: str | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chip", required=True, type=Path, help="pic_layouts/chips/<slug>")
    ap.add_argument("steps", nargs="+", choices=(*STEPS, "all"))
    ap.add_argument("--lenient", action="store_true", help="lvs: report strict findings as warnings")
    ap.add_argument("--date", help="lvs: provenance.generatedAt (ISO date)")
    a = ap.parse_args(argv)
    chip = Chip(a.chip, module)
    steps = list(STEPS) if "all" in a.steps else [s for s in STEPS if s in a.steps]
    scratch = chip.dir / ".scratch"
    scratch.mkdir(exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    summary: list[str] = []
    rc = 0
    for s in steps:
        path = scratch / f"run_{s}_{stamp}.log"
        t0 = time.time()
        with path.open("w") as f:
            tee = Tee(sys.stdout, f)
            print(f"== {s} ({chip.slug})", file=tee)
            with contextlib.redirect_stdout(tee):
                code = RUN[s](chip, a, tee)  # type: ignore[arg-type]
            print(f"== {s} {'PASS' if code == 0 else 'FAIL'} ({time.time() - t0:.1f} s) log {rel(path)}",
                  file=tee)
        summary.append(f"{s} {'PASS' if code == 0 else 'FAIL'}")
        if code:
            rc = 1
            break
    print("RUN", "PASS" if rc == 0 else "FAIL", "; ".join(summary))
    return rc


if __name__ == "__main__":
    sys.exit(main())
