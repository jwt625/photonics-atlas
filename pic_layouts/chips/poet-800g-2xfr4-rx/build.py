"""Top assembly of the POET 800G 2x400G-FR4 receive optical engine -> outputs/layout.gds.

Hierarchy = netlist blocks: top `poet_800g_2xfr4_rx` > blocks demux1, demux2 (AWG demultiplexers, their input and
output routing), loops (two loopbacks), rx (photodiode-array and TIA die footprints, teardrops, bumps), rfout (the
TIA's eight high-speed output line pairs and their net labels), pdtia (the eight
photodiode-to-TIA line pairs and their net labels), frame (die outline, pads, white squares, logo extent)
and the isolation trench > unit cells. Instance names = netlist ids.
Block seams: demux<k>.o_lane<i> meet rx.o_lane<4(k-1)+i> (blocks/demux.py, blocks/rx.py).

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/poet-800g-2xfr4-rx build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "poet_800g_2xfr4_rx"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.demux import demux_block
    from .blocks.frame import frame_block
    from .blocks.loops import loops_block
    from .blocks.pdtia import pdtia_block
    from .blocks.plan import L, P, raw
    from .blocks.rfout import rfout_block
    from .blocks.rx import rx_block
    from .cells import dies

    top = gf.Component(name=TOP)
    top.add_ref(frame_block(), name="frame")
    rx = top.add_ref(rx_block(), name="rx")
    for k in (1, 2):
        d = top.add_ref(demux_block(k), name=f"demux{k}")
        for i in range(1, 5):
            a, b = d.ports[f"o_lane{i}"], rx.ports[f"o_lane{4 * (k - 1) + i}"]
            if abs(a.center[0] - b.center[0]) > 1e-3 or abs(a.center[1] - b.center[1]) > 1e-3:
                raise ValueError(f"seam demux{k}.o_lane{i} {a.center} != rx {b.center}")
    top.add_ref(loops_block(), name="loops")
    top.add_ref(rfout_block(), name="rfout")
    top.add_ref(pdtia_block(), name="pdtia")
    tr = raw()["trench"]
    top.add_ref(dies.trench("isolation_trench", tuple(P(*tr["p0"])), tuple(P(*tr["p1"])), L(tr["width_px"])),
                name="trench")
    return top


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote {out} top={c.name} cells={len(c.called_cells()) + 1}")


if __name__ == "__main__":
    main()
