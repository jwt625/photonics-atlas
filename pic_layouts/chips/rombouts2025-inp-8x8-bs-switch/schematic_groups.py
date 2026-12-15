"""Blocks of the schematic inside the switch paths and their names (config/schematic.yaml).

The photograph runs from the gate SOAs (right) through the guides that lead up or down to the outputs to the combiners
(left). The views follow that order: gates, crossings near the gates (picture x above 480 px), the gate SOAs of inputs 1
and 2 that sit further left, crossings left of them. Crossings are grouped by picture region until a view holds about 25
of them. A guide piece that only passes a group is drawn as a device with two ends in a block beside that group, so that
no wire has to run through a box.
"""

from __future__ import annotations

import math

from pic_layouts.harness import geom


def span(ids: set[int], one: str) -> str:
    """Words such as "input 3", "inputs 1 and 2" or "inputs 3 to 8"."""
    v = sorted(ids)
    if len(v) == 1:
        return f"{one} {v[0]}"
    if len(v) > 2 and v == list(range(v[0], v[-1] + 1)):
        return f"{one}s {v[0]} to {v[-1]}"
    return f"{one}s {', '.join(map(str, v[:-1]))} and {v[-1]}"


def short_span(ids: set[int]) -> str:
    v = sorted(ids)
    return f"{v[0]}-{v[-1]}" if len(v) > 2 and v == list(range(v[0], v[-1] + 1)) else ",".join(map(str, v))


def guides(links: set[str]) -> tuple[str, str]:
    """(words, short label) of a set of guides: by their inputs or by their outputs, whichever are fewer."""
    i = {int(k[1]) for k in links}
    o = {int(k[3]) for k in links if k[0] == "i"}
    if len(o) < len(i) and all(k[0] == "i" for k in links):
        return f"to {span(o, 'output')}", f"Out {short_span(o)}"
    return f"from {span(i, 'input')}", f"In {short_span(i)}"


class Groups:
    def __init__(self, p, g: dict) -> None:
        self.p, self.g = p, g
        self.px = {d.id: geom.um_to_px(*d.xy) for d in p.devs.values()}
        self.flat: dict[str, tuple[str, str]] = {}  # crossing -> (flatter guide, steeper guide)
        for w in p.wires:
            for e in (w.a, w.b):
                if e and p.devs[e[0]].kind == "crossing":
                    a = p.devs[e[0]].ports[e[1]][1] % 180
                    k = int(abs(a - 90) < 45)
                    f = list(self.flat.get(e[0], ("", "")))
                    f[k] = w.link
                    self.flat[e[0]] = (f[0], f[1])
        self.lead_soa = {t.pad: t.soa for t in p.leads}
        self.regions = g.get("regions") or []
        self.passes = g.get("passes") or []
        self.ends = {
            k: b["id"] for b in [*g["blocks"], *self.passes] for k in b.get("open_ends", [])
        }  # open combiner input -> block
        self.parent = {b["id"]: b.get("parent") for b in [*g["blocks"], *self.regions, *self.passes] if "id" in b}
        self.of = {d.id: self._of(d) for d in p.devs.values()}
        self.wire: dict[str, str] = {}  # guide pieces drawn as a device -> block
        rev = {}
        for w in p.wires:
            if w.a and w.b and w.block == "fabric":
                a, b = w.a[0], w.b[0]
                if w.link.endswith("_stub"):  # placed from the combiner outwards
                    a, b = b, a
                rev[w.id] = (self.chain(self.of[a]), self.chain(self.of[b]))
        for q in self.passes:
            for w, (ca, cb) in rev.items():
                if w not in self.wire and ca & set(q["from"]) and cb & set(q["to"]) and w in q.get("pieces", [w]):
                    self.wire[w] = q.get("into") or q["id"]

    def chain(self, b: str | None) -> set[str]:
        out = set()
        while b:
            out.add(b)
            b = self.parent.get(b)
        return out

    def _of(self, d) -> str:
        if d.role == "pad":
            soa = self.lead_soa.get(d.id)
            return self.of_soa(self.p.devs[soa]) if soa else "metal"
        if d.block != "fabric":
            return d.block
        if d.role == "cross":
            x, y = self.px[d.id]
            hit = ""
            for r in self.regions:  # parents before children: the last hit is the innermost
                (x0, x1), (y0, y1) = r.get("x", (0, math.inf)), r.get("y", (0, math.inf))
                if (r["parent"] == hit or not hit) and x0 <= x < x1 and y0 <= y < y1:
                    hit = r["id"]
            return hit
        return self.of_soa(d)

    def of_soa(self, d) -> str:
        if d.block != "fabric":
            return d.block
        k = int(d.id[5] if d.role == "split" else d.id[1])
        return f"gates_{k}" + ("_west" if self.px[d.id][0] < float(self.g["west_gates_below_x_px"]) else "")

    def blocks(self) -> list[dict]:
        """Blocks below `fabric`, in display order, with the region names worked out from the guides in them."""
        out = [{k: b[k] for k in ("id", "parent", "name", "short")} for b in self.g["blocks"]]
        for r in self.regions:
            b = {k: r[k] for k in ("id", "parent")}
            xs = [x for x in self.flat if r["id"] in self.chain(self.of[x])]
            (h, hs), (v, vs) = guides({self.flat[x][0] for x in xs}), guides({self.flat[x][1] for x in xs})
            b["name"] = r.get("name") or f"Crossings of guides {h} with guides {v}" + (
                f", {r['part']}" if "part" in r else ""
            )
            b["short"] = r.get("short") or f"{hs} x {vs}" + (f", {r['part'].split()[0]}" if "part" in r else "")
            out.append(b)
        seen: dict[tuple[str, str], int] = {}
        for q in self.passes:
            if "id" not in q:
                continue
            b = {k: q[k] for k in ("id", "parent")}
            if "name" in q:
                b.update(name=q["name"], short=q["short"])
            else:
                ls = {w.rsplit("_w", 1)[0] for w, at in self.wire.items() if at == q["id"]}
                w, _ = guides({k.removesuffix("_stub") for k in ls})
                n = seen[q["parent"], w] = seen.get((q["parent"], w), 0) + 1
                b.update(name=f"Guides {w} that pass these crossings" + (f" ({n})" if n > 1 else ""), short=q["short"])
            out.append(b)
        return out
