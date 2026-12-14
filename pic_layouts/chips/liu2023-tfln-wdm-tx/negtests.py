"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count; unmated optical ports count under `ports`, `optical` is WG
continuity inside port faces). Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when
every case is caught; logs stay).

    a  shift block mod2 by 0.5 um            -> ports (block seam o_loop / o_ch unmated)
    b  M3 bridge across the ch1 electrode gap -> metal (SHORT between the two electrode nets)
    c  delete route mod3_in                  -> ports (input coupler and B port unmated)
    d  move wdm_mwg2 left by 2 um            -> wg (overlap with the straight before it)
    e  checks with a 95 um bend minimum       -> bends (every 91.9 um bend reported)
    f  move the ch4 lower label onto the upper electrode -> metal (SHORT: two names on one island)
    g  swap the names of routes mod1_in and mod1_link -> conn (each route's ports on the other's pieces)
    h  swap the ch1 upper and lower electrode labels -> nets (netlist net not on its electrode)
    active  ch1 upper electrode (M3) shifted 20 um away from the cavity -> active (FAR, beyond 1.0 um)
Run from the repository root:
    uv run python -m pic_layouts.chips.liu2023-tfln-wdm-tx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import sys
from pathlib import Path

from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent


def bridge(v: Variant) -> None:
    top = v.inst("mod_ch1", "mod1_el_top").dbbox()
    x = (top.left + top.right) / 2
    v.add_box("mod_ch1", "M3", (x, top.bottom - 6.0, x + 3.0, top.bottom + 1.0))


def label_swap(v: Variant) -> None:
    up = v.inst("mod_ch4", "mod4_el_top").dbbox().center()
    v.move_label("mod_ch4", "_lower$", up.x + 5.0, up.y)


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block mod2 shifted 0.5 um", lambda v: v.move("top", "mod2", 0.5)),
    Case("b", "metal", "M3 bridge across the ch1 electrode gap", bridge),
    Case("c", "ports", "route mod3_in deleted", lambda v: v.delete_instance("mod_ch3", "mod3_in")),
    Case("d", "wg", "wdm_mwg2 moved 2 um left", lambda v: v.move("wdm", "wdm_mwg2", -2.0)),
    Case("e", "bends", "95 um bend minimum", None, extra=["--min-radius", "95"]),
    Case("f", "metal", "ch4 lower label on the upper electrode", label_swap),
    Case("g", "conn", "route names mod1_in and mod1_link swapped",
         lambda v: v.swap_names("mod_ch1", "mod1_in", "mod1_link")),
    Case("h", "nets", "ch1 electrode labels swapped",
         lambda v: v.swap_labels("mod_ch1", "ch1_electrode_upper", "ch1_electrode_lower")),
    Case("active", "active", "ch1 upper electrode shifted 20 um away from the cavity",
         shift_device("mod_ch1", "mod1_el_top", "M3", 0.0, 20.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
