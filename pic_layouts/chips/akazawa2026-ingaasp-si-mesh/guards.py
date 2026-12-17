"""Conditions on the device layers that the layout checks do not read. build.py runs them on every build and stops on the first
failure; negtests.py runs them on broken copies of the GDS. Each takes the top cell and the placement plan, raises
SystemExit with the reason, and returns one line for the log.

membrane     44 pieces, each length + 2 x mem_over long, at their place about the rib between the electrode ends: mem_common on
             the common side, mem_gate_in on the gate side (config/cells.yaml ps)
contacts     88 openings under metal, 44 of them fully on a membrane, 44 clear of any membrane
slab         44 pieces of thin silicon, each si_half to both sides of the rib between the electrode ends, that carry the 88
             contact strips
gaps         two guides of full width at the stated gap over the straight part of the 28 couplers and the 24 filter couplers
pads         one contact area inside each of the 68 pads; the label of each spare pad on that pad
"""

from __future__ import annotations

import klayout.db as kdb

from pic_layouts.harness import chipcfg

TOL = 0.005  # um, half width of a difference that still counts as grid noise


def _rec(cell: kdb.Cell, name: str) -> kdb.Region:
    li = cell.layout().find_layer(*chipcfg.layer(name))
    if li is None:
        raise SystemExit(f"layer {name} is not in the layout")
    return kdb.Region(cell.begin_shapes_rec(li)).merged()


def _box(x0: float, y0: float, x1: float, y1: float, dbu: float) -> kdb.Region:
    return kdb.Region(kdb.DBox(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)).to_itype(dbu))


def _params(section: str) -> dict:
    return dict(chipcfg.active().load("cells.yaml")[section])


def _shifters(p) -> list[tuple[float, float, int]]:
    """x, y of the guide and the side of the gate (+1 up) of every phase shifter."""
    out = []
    for m in p.modules.values():
        x, y = m.xy
        a = p.cellargs[m.kind]["arm"]
        out += [(x, y, -1 if m.flip else 1)] if m.kind == "mzi_side" else [(x, y + a, 1), (x, y - a, -1)]
    return out


def membrane(cell: kdb.Cell, p) -> str:
    q, dbu, sh = _params("ps"), cell.layout().dbu, _shifters(p)
    mem, half = _rec(cell, "INGAASP"), float(q["length"]) / 2
    want, strip = kdb.Region(), kdb.Region()
    for x, y, up in sh:
        want += _box(x - half, y - up * float(q["mem_common"]), x + half, y + up * float(q["mem_gate_in"]), dbu)
        strip += _box(x - half, y - 40.0, x + half, y + 40.0, dbu)
    d = ((mem & strip) ^ want).sized(-round(TOL / dbu))
    if not d.is_empty() or mem.count() != len(sh):
        raise SystemExit(f"membrane: {mem.count()} pieces for {len(sh)} phase shifters, off its place at {d.bbox().to_dtype(dbu)}")
    long = 2 * (half + float(q["mem_over"]))
    bad = [b.bbox().to_dtype(dbu) for b in mem.each() if abs(b.bbox().width() * dbu - long) > TOL]
    if bad:
        raise SystemExit(f"membrane: {len(bad)} of {len(sh)} pieces are not {long:g} um long, first {bad[0]}")
    return f"membrane: {len(sh)} pieces, {long:g} um long, each at its place over the rib"


def contacts(cell: kdb.Cell, p) -> str:
    n = len(_shifters(p))
    con, mem, m1 = _rec(cell, "CONTACT"), _rec(cell, "INGAASP"), _rec(cell, "M1")
    on = con.interacting(mem)
    off = con - m1
    part = on - mem
    if con.count() != 2 * n or on.count() != n or not off.is_empty() or not part.is_empty():
        raise SystemExit(
            f"contacts: {con.count()} openings (expected {2 * n}), {on.count()} on a membrane (expected {n}), "
            f"{off.count()} places outside the metal, {part.count()} over the edge of a membrane"
        )
    return f"contacts: {con.count()} openings under metal, {n} of them inside a membrane"


def slab(cell: kdb.Cell, p) -> str:
    n, dbu = len(_shifters(p)), cell.layout().dbu
    thin, q = _rec(cell, "SLAB90"), _params("ps")
    hi = float(q["si_half"]) - float(q["rim"]) - float(q["strip_in"])
    strips = kdb.Region()
    for b in _rec(cell, "WG").each():
        if abs(b.bbox().height() * dbu - hi) < TOL and b.bbox().width() * dbu > float(q["length"]):
            strips.insert(b)
    bare = strips - thin
    half, sh = float(q["length"]) / 2, float(q["si_half"])
    want, strip = kdb.Region(), kdb.Region()
    for x, y, _ in _shifters(p):
        want += _box(x - half, y - sh, x + half, y + sh, dbu)
        strip += _box(x - half, y - 40.0, x + half, y + 40.0, dbu)
    d = ((thin & strip) ^ want).sized(-round(TOL / dbu))
    if thin.count() != n or strips.count() != 2 * n or not bare.is_empty() or not d.is_empty():
        raise SystemExit(
            f"slab: {thin.count()} pieces of thin silicon (expected {n}), {strips.count()} contact strips (expected {2 * n}), "
            f"{bare.count()} places of a strip beside the slab, {d.count()} places off the rib"
        )
    return f"slab: {n} pieces, each at its place under the rib, carry {strips.count()} contact strips"


def gaps(cell: kdb.Cell, p) -> str:
    from .cells.devices import flt_drop

    dbu, w, gap = cell.layout().dbu, float(_params("xsection")["width"]), float(_params("coupler")["gap"])
    pitch, wg = gap + w, _rec(cell, "WG")
    at = []
    for m in p.modules.values():
        k, (x, y), up = p.cellargs[m.kind], m.xy, -1 if m.flip else 1
        xs = [k["x_in"], k["x_out"]] if m.kind == "mzi_in" else [k["x_dc"]]
        at += [(f"coupler of {m.id}", x + v, y + (up * k["arm"] if m.kind == "mzi_side" else 0.0), float(_params("coupler")["half_straight"])) for v in xs]
    at += [(n, x, y - flt_drop() - pitch / 2, float(_params("filter")["half_straight"])) for n, (x, y) in p.filters.items()]
    bad = []
    for n, x, y, h in at:
        h -= 0.05
        want = _box(x - h, y + gap / 2, x + h, y + gap / 2 + w, dbu) + _box(x - h, y - gap / 2 - w, x + h, y - gap / 2, dbu)
        seen = wg & _box(x - h, y - pitch, x + h, y + pitch, dbu)
        if not (seen ^ want).sized(-2).is_empty():
            bad.append(n)
    if bad:
        raise SystemExit(f"gaps: {len(bad)} of {len(at)} couplers without two guides {gap:g} um apart: {', '.join(bad[:4])}")
    return f"gaps: {len(at)} couplers with two guides {gap:g} um apart over the straight part"


def pads(cell: kdb.Cell, p) -> str:
    q, ly = _params("pad"), cell.layout()
    w, h, opening = float(q["w"]) / 2, float(q["h"]) / 2, _rec(cell, "PADOPEN")
    bad = []
    for n, (x, y) in p.pads.items():
        one = opening.inside(_box(x - w, y - h, x + w, y + h, ly.dbu))
        if one.count() != 1:
            bad.append(n)
    if bad or opening.count() != len(p.pads):
        raise SystemExit(f"pads: {opening.count()} contact areas for {len(p.pads)} pads, none inside {', '.join(bad[:4]) or '-'}")
    li, names = ly.find_layer(*chipcfg.layer("NET_LABEL")), {}
    it = cell.begin_shapes_rec(li)
    while not it.at_end():
        s = it.shape()
        if s.is_text() and s.text_string.startswith("spare_"):
            t = it.trans() * s.text.trans.disp.to_p()
            names[s.text_string] = (t.x * ly.dbu, t.y * ly.dbu)
        it.next()
    spare = {f"spare_{n[4:]}": xy for n, xy in p.pads.items() if n not in p.pad_use}
    off = [n for n, (x, y) in spare.items() if n not in names or abs(names[n][0] - x) > w or abs(names[n][1] - y) > h]
    if off or len(names) != len(spare):
        raise SystemExit(f"pads: label of a spare pad not on its pad: {', '.join(off) or sorted(names)}")
    return f"pads: {len(p.pads)} contact areas inside their pads, {len(spare)} labelled spare pads"


ALL = (membrane, contacts, slab, gaps, pads)


def run(cell: kdb.Cell, p) -> list[str]:
    return [f(cell, p) for f in ALL]
