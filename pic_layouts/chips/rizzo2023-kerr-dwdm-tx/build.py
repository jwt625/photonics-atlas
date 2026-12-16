"""Top assembly of the Rizzo 2023 32-channel Kerr-comb DWDM transmitter -> outputs/layout.gds.

Hierarchy = netlist blocks: top `rizzo2023-kerr-dwdm-tx` > edge (eight edge couplers), rmzi_L1, rmzi_L2U, rmzi_L2L (the
de-interleaver cells), deint (their lines and tap), rmzi_U2U, rmzi_U2L, rmzi_U1 (the interleaver cells), intl (their lines
and tap), loops (feeds, left-side loops, crossings), bankA-bankD (eight microdisk modulators each with RF pads and the
bus-tap splitter), dc (88 pads, every d.c. trace, net labels), fill, fill_m, fill_s, logos > unit cells. Instance names
= netlist ids. Seams (checked here): every optical port pair between two blocks and every d.c. trace end.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/rizzo2023-kerr-dwdm-tx build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "rizzo2023-kerr-dwdm-tx"


def _seam(a, b, what: str) -> None:
    if np.hypot(a.center[0] - b.center[0], a.center[1] - b.center[1]) > 1.5e-3:
        raise ValueError(f"seam {what}: {a.center} != {b.center}")


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from .blocks import dc, field, geo, optics

    top = gf.Component(name=TOP)
    field.outline(top)
    edge = top.add_ref(optics.edge_block(), name="edge")
    cell = {}
    for u in geo.RMZI:
        r = top.add_ref(optics.rmzi_block(u), name=f"rmzi_{u}")
        if geo.rmzi_sign(u) < 0:
            r.mirror_y()
        r.move(tuple(geo.rmzi_origin(u)))
        cell[u] = r
    de = top.add_ref(optics.deint_block(), name="deint")
    il = top.add_ref(optics.intl_block(), name="intl")
    lp = top.add_ref(optics.loops_block(), name="loops")
    bank = {b: top.add_ref(optics.bank_block(b), name=f"bank{b}") for b in geo.BANKS}

    def west(u: str, w: str):  # west port of a cell on the die's north / south side
        up = (w == "n") == (geo.rmzi_sign(u) > 0)
        return cell[u].ports["o_up" if up else "o_dn"]

    for blk, s1, up, lo, ec, tap in ((de, "L1", "L2U", "L2L", 7, 8), (il, "U1", "U2U", "U2L", 3, 4)):
        _seam(blk.ports["o_s1n"], west(s1, "n"), f"{s1} n")
        _seam(blk.ports["o_s1s"], west(s1, "s"), f"{s1} s")
        _seam(blk.ports["o_u"], cell[up].ports["o_in"], f"{up} in")
        _seam(blk.ports["o_l"], cell[lo].ports["o_in"], f"{lo} in")
        _seam(blk.ports["o_s1"], cell[s1].ports["o_in"], f"{s1} in")
        _seam(blk.ports["o_ec"], edge.ports[f"o_ec{ec}"], f"ec{ec}")
        _seam(blk.ports["o_tap"], edge.ports[f"o_ec{tap}"], f"ec{tap}")
    for b in geo.BANKS:
        u, w = optics.FEED[b]
        _seam(lp.ports[f"o_feed{b}_in"], west(u, w), f"feed {b} in")
        _seam(lp.ports[f"o_feed{b}"], bank[b].ports["o_in"], f"feed {b}")
        _seam(lp.ports[f"o_{b}i"], bank[b].ports["o_t1"], f"tap {b} upper")
        _seam(lp.ports[f"o_{b}o"], bank[b].ports["o_t2"], f"tap {b} lower")
        u, w = optics.MERGE[b]
        o = {"D": "Di2", "C": "Ci", "B": "Bo", "A": "Ao2"}[b]
        _seam(lp.ports[f"o_{o}_out"], west(u, w), f"merge {b}")
    for k in (1, 2, 5, 6):
        _seam(lp.ports[f"o_ec{k}"], edge.ports[f"o_ec{k}"], f"ec{k}")
    d = top.add_ref(dc.dc_block(), name="dc")
    for t in dc.traces():
        dev, p = t.device.split(".")
        if dev.startswith("mod"):
            q = bank[dev[3]].ports[f"e_{dev[4:]}_{p[1]}"]
        else:
            u, which = dev.rsplit("_", 1)
            q = cell[u].ports[f"e_{which}{p[1]}"]
        _seam(d.ports[f"e_{t.net}"], q, t.name)
    top.add_ref(field.logos_block(), name="logos")
    fl = field.fill_block(top)
    top.add_ref(fl, name="fill")
    fm, fs = field.fine_fill_blocks(top)
    top.add_ref(fm, name="fill_m")
    top.add_ref(fs, name="fill_s")
    print(
        f"fine fill: {fm.info['squares']} squares in {fm.info['arrays']} arrays, smallest: {fs.info['squares']} in "
        f"{fs.info['arrays']}"
    )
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
