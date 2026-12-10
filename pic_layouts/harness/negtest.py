"""Negative tests of the layout checks: break a copy of the built GDS in a known way, run checks on the one class
the break targets, and expect exit 1 with a non-zero count in that class.

A chip's `negtests.py` lists cases and calls `run_cases`:

    from pic_layouts.harness.negtest import Case, run_cases

    CASES = [
        Case("a", "ports", "block mod2 moved 0.5 um", lambda v: v.move("top", "mod2", 0.5)),
        Case("b", "metal", "M3 bridge across the ch1 gap", lambda v: v.add_box("mod_ch1", "M3", (x0, y0, x1, y1))),
        Case("c", "ports", "route mod3_in deleted", lambda v: v.delete_instance("mod_ch3", "mod3_in")),
        Case("e", "bends", "minimum radius raised", None, extra=["--min-radius", "95"]),      # unmodified GDS
        Case("g", "ports", "allowlist removed", None, config=("checks.yaml", drop_allow)),   # edited config copy
    ]

    def main() -> int:
        return run_cases(CHIP, CASES)

Variant edits (instance = (parent cell, instance name); names are the GDS instance names = netlist ids):
    delete_instance(parent, name, prune=True)   remove it; prune its cell tree when nothing else references it
    move(parent, name, dx, dy=0)                shift by (dx, dy) um
    rename(parent, name, new)                   change the instance name (LVS / registry negative tests)
    delete_label(cell, pattern, layer)          remove texts whose string matches the regex (default NET_LABEL)
    move_label(cell, pattern, x, y)             move matching texts to (x, y) um
    add_box(cell, layer, (x0, y0, x1, y1))      add a rectangle (a bridge, a stray shape)
    cut_metal(cell, layer, (x0, y0, x1, y1))    subtract a box from the cell's own shapes on a layer (an open)

Each case writes <out>/neg_<tag>.gds (and config copies under <out>/cfg_<tag>/) plus <out>/neg_<tag>.log. Default out
is <chip>/.scratch/negtests/. Cleanup: run_cases removes the copies it wrote when every case passes (logs stay), and
keeps everything for inspection when a case is not caught; --keep keeps them always. Nothing else is deleted.
Checks run with `--only <class>` so large chips spend seconds per case, not the full suite.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import klayout.db as kdb
import yaml

from pic_layouts.harness import chipcfg

REPO = Path(__file__).resolve().parents[2]
COUNT_RE = re.compile(r"CHECKS (PASS|FAIL) (\{.*\})")

Box = tuple[float, float, float, float]


class Variant:
    """A writable copy of a GDS (KLayout Layout) with named edits."""

    def __init__(self, gds: Path) -> None:
        self.layout = kdb.Layout()
        self.layout.read(str(gds))
        self.dbu = self.layout.dbu

    def cell(self, name: str) -> kdb.Cell:
        c = self.layout.cell(name)
        if c is None:
            raise KeyError(f"cell {name!r} not in the GDS")
        return c

    def top(self) -> str:
        return str(self.layout.top_cell().name)

    def inst(self, parent: str, name: str) -> kdb.Instance:
        parent = self.top() if parent == "top" else parent
        for inst in self.cell(parent).each_inst():
            if inst.property(0) == name:
                return inst
        raise KeyError(f"instance {parent}/{name} not in the GDS")

    def layer(self, layer: str | tuple[int, int]) -> int:
        ln, dt = chipcfg.layer(layer) if isinstance(layer, str) else layer
        return int(self.layout.layer(ln, dt))

    def delete_instance(self, parent: str, name: str, prune: bool = True) -> None:
        i = self.inst(parent, name)
        ci = i.cell_index
        i.delete()
        if prune and self.layout.cell(ci).parent_cells() == 0:
            self.layout.prune_cell(ci, -1)

    def move(self, parent: str, name: str, dx: float, dy: float = 0.0) -> None:
        self.inst(parent, name).transform(kdb.DTrans(dx, dy))

    def rename(self, parent: str, name: str, new: str) -> None:
        self.inst(parent, name).set_property(0, new)

    def _texts(self, cell: str, pattern: str, layer: str | tuple[int, int]) -> list[kdb.Shape]:
        rx = re.compile(pattern)
        sh = self.cell(cell).shapes(self.layer(layer))
        hits = [s for s in sh.each() if s.is_text() and rx.search(s.text_string)]
        if not hits:
            raise KeyError(f"no text matching {pattern!r} in {cell}")
        return hits

    def delete_label(self, cell: str, pattern: str, layer: str | tuple[int, int] = "NET_LABEL") -> int:
        hits = self._texts(cell, pattern, layer)
        for s in hits:
            s.delete()
        return len(hits)

    def move_label(self, cell: str, pattern: str, x: float, y: float,
                   layer: str | tuple[int, int] = "NET_LABEL") -> int:
        hits = self._texts(cell, pattern, layer)
        for s in hits:
            t = s.dtext
            t.x, t.y = x, y
            s.dtext = t
        return len(hits)

    def add_box(self, cell: str, layer: str | tuple[int, int], box: Box) -> None:
        self.cell(cell).shapes(self.layer(layer)).insert(kdb.DBox(*box))

    def cut_metal(self, cell: str, layer: str | tuple[int, int], box: Box) -> None:
        """Subtract a box from the cell's own shapes on `layer` (child cells are not touched)."""
        li = self.layer(layer)
        shapes = self.cell(cell).shapes(li)
        reg = kdb.Region(shapes)
        cut = kdb.Region(kdb.DBox(*box).to_itype(self.dbu))
        if (reg & cut).is_empty():
            raise ValueError(f"cut box {box} misses every {layer} shape in {cell}")
        for s in [s for s in shapes.each() if not s.is_text()]:
            s.delete()
        shapes.insert(reg - cut)

    def write(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.layout.write(str(path))
        return path


@dataclass
class Case:
    tag: str
    expect: str                                     # check class that must fail: wg optical metal ports bends
    note: str
    edit: Callable[[Variant], Any] | None = None    # None: the unmodified GDS
    extra: list[str] = field(default_factory=list)  # extra checks arguments (--min-radius 95)
    config: tuple[str, Callable[[dict[str, Any]], Any]] | None = None  # (config file, edit of its parsed yaml)
    only: str | None = None                         # checks --only; default: the expected class


def config_copy(chip: Path, out: Path, name: str, edit: Callable[[dict[str, Any]], Any]) -> Path:
    """Chip folder copy (config/ and the chip-level yaml files, e.g. netlist.yaml) with config/<name> edited; the
    original config is never written."""
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(chip / "config", out / "config")
    for f in chip.glob("*.yaml"):
        shutil.copy(f, out / f.name)
    p = out / "config" / name
    d = yaml.safe_load(p.read_text())
    edit(d)
    p.write_text(yaml.safe_dump(d, sort_keys=False))
    return out


def run_checks(chip: Path, gds: Path, only: str, extra: Sequence[str] = ()) -> tuple[int, str]:
    cmd = [sys.executable, "-m", "pic_layouts.harness.checks", "--chip", str(chip), str(gds), "--only", only, *extra]
    r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, check=False)
    return r.returncode, r.stdout + r.stderr


def caught(code: int, out: str, cls: str) -> tuple[bool, str]:
    m = COUNT_RE.search(out)
    counts = m.group(2) if m else "?"
    return code == 1 and m is not None and re.search(rf"'{cls}': [1-9]", counts) is not None, counts


def run_cases(chip: Path, cases: Sequence[Case], gds: Path | None = None, out: Path | None = None,
              keep: bool = False, tags: Sequence[str] | None = None) -> int:
    chip = Path(chip).resolve()
    chipcfg.use(chip)
    gds = gds or chip / str(yaml.safe_load((chip / "config" / "lvs.yaml").read_text())["gds"])
    out = out or chip / ".scratch" / "negtests"
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    bad = 0
    for c in cases:
        if tags and c.tag not in tags:
            continue
        t0 = time.time()
        g = gds
        if c.edit is not None:
            v = Variant(gds)
            c.edit(v)
            g = v.write(out / f"neg_{c.tag}.gds")
            written.append(g)
        ch = chip
        if c.config is not None:
            ch = config_copy(chip, out / f"cfg_{c.tag}", *c.config)
            written.append(ch)
        code, text = run_checks(ch, g, c.only or c.expect, c.extra)
        (out / f"neg_{c.tag}.log").write_text(text)
        hit, counts = caught(code, text, c.expect)
        bad += not hit
        print(f"{c.tag} expect {c.expect:8s} -> exit {code} {counts} {'ok' if hit else 'NOT CAUGHT'} "
              f"({time.time() - t0:.0f} s) {c.note}", flush=True)
    if not bad and not keep:
        for p in written:
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    print("NEGATIVE TESTS", "PASS" if bad == 0 else f"FAIL ({bad})",
          "" if bad == 0 and not keep else f"copies kept in {out}")
    return 1 if bad else 0


def cli(chip: Path, cases: Sequence[Case], doc: str | None = None, argv: Sequence[str] | None = None) -> int:
    """Standard negtests CLI for a chip: [--gds PATH] [--out DIR] [--keep] [--tags a,c]."""
    ap = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gds", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--keep", action="store_true", help="keep the GDS / config copies even when every case passes")
    ap.add_argument("--tags", help="comma list of case tags to run")
    a = ap.parse_args(argv)
    return run_cases(chip, cases, a.gds, a.out, a.keep, a.tags.split(",") if a.tags else None)
