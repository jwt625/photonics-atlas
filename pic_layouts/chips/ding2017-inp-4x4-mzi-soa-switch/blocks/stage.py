"""Stage cell: one Mach-Zehnder switch with its two SOAs, drawn in top-cell coordinates (the stage instance sits at the
origin of the top), so that its leaves keep the picture positions.

Leaves (instance names; netlist ids are <stage>_<leaf>): mmi1, pm1 (upper arm), pm2 (lower arm), mmi2, soa1 (upper),
soa2 (lower); f1..f6 the S-bend fans (mmi1 -> pm1 / pm2, pm1 / pm2 -> mmi2, mmi2 -> soa1 / soa2); pp1..pp4 the round
modulator pads (pp1 / pp2 upper / lower at the input end of the modulator, pp3 / pp4 at its output end) and l1..l4 their
leads; sp1 / sp2 the L pads of soa1 / soa2.
Stage ports (for the routes): mmi1.o1 / o2 (inputs), soa1.o2 / soa2.o2 (outputs), read through the leaves.
Net labels (NET_LABEL, qualified by the stage instance): pm1, pm2 on the input-end pads, soa1, soa2 on the L-pad bars.
"""

from __future__ import annotations

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells import route
from ..cells.common import params
from . import geo


def stage_cell(sid: str) -> gf.Component:
    st = geo.stage(sid)
    f = st.f
    c = gf.Component(name=f"stage_{sid}")
    ref = {}

    def put(name: str, cell: gf.Component, x: float, y: float):
        r = c.add_ref(cell, name=name)
        r.move((geo.snap(x), geo.snap(y)))
        ref[name] = r
        return r

    put("mmi1", dv.mmi(f), st.m1_in, st.yc)
    put("mmi2", dv.mmi(f), st.m2_in, st.yc)
    for k in (1, 2):
        put(f"pm{k}", dv.pm(f, st.lpm), st.x_in, st.arm_y(k))
        put(f"soa{k}", dv.soa(f, st.soa_len), st.soa_in, st.soa_y[k - 1])

    def port(name: str, p: str) -> np.ndarray:
        return np.round(np.array(ref[name].ports[p].center, float), 3)

    fans = (("f1", "mmi1", "o3", "pm1", "o1"), ("f2", "mmi1", "o4", "pm2", "o1"), ("f3", "pm1", "o2", "mmi2", "o1"),
            ("f4", "pm2", "o2", "mmi2", "o2"), ("f5", "mmi2", "o3", "soa1", "o1"), ("f6", "mmi2", "o4", "soa2", "o1"))
    radii = {}
    for fid, a, pa, b, pb in fans:
        C, R = route.sbend(port(a, pa), port(b, pb))
        radii[fid] = R
        r = c.add_ref(route.route_cell(f"fan_{sid}_{fid}", C, R), name=fid)
        ref[fid] = r

    # stage ports for the routes: the coupler inputs and the SOA outputs
    for leaf, pn in (("mmi1", "o1"), ("mmi1", "o2"), ("soa1", "o2"), ("soa2", "o2")):
        c.add_port(f"{leaf}_{pn}", port=ref[leaf].ports[pn])

    # modulator pads and leads; pads[] = upper-west, lower-west, upper-east, lower-east
    land = float(params("pm")["lead_land_um"])
    west_in = f > 0
    order = {"pp1": 0 if west_in else 2, "pp2": 1 if west_in else 3, "pp3": 2 if west_in else 0, "pp4": 3 if west_in else 1}
    for k, (pn, i) in enumerate(order.items(), start=1):
        x, y = st.pads[i]
        put(pn, dv.pad(), x, y)
        arm = 1 if pn in ("pp1", "pp3") else 2
        end = "e1" if pn in ("pp1", "pp2") else "e2"
        e = port(f"pm{arm}", end)
        ld = dv.lead(f"lead_{sid}_{k}", [(geo.snap(x), geo.snap(y)), (float(e[0]), float(e[1]))])
        ref[f"l{k}"] = c.add_ref(ld, name=f"l{k}")
        if abs(abs(e[0] - st.x_in if end == "e1" else e[0] - st.x_out) - land) > 1e-3:
            raise ValueError(f"{sid} {pn}: lead lands off the electrode end")
    for k, kind in ((1, "up"), (2, "lo")):
        put(f"sp{k}", dv.lpad(kind, st.soa_len), st.soa_x, st.soa_y[k - 1])

    # net labels
    for k in (1, 2):
        x, y = st.pads[order[f"pp{k}"]]
        checks.net_label(c, f"pm{k}", (geo.snap(x), geo.snap(y)))
    lp, sp = params("lpad"), params("soa")
    bw, bh, fw = float(lp["bar_width_um"]), float(lp["bar_height_um"]), float(sp["contact_width_um"])
    x0 = st.soa_x - dv.foot(st.soa_len) / 2
    checks.net_label(c, "soa1", (geo.snap(x0 + bw / 2), geo.snap(st.soa_y[0] + fw / 2 + bh / 2)))
    x1 = st.soa_x + dv.foot(st.soa_len) / 2
    checks.net_label(c, "soa2", (geo.snap(x1 - bw / 2), geo.snap(st.soa_y[1] - fw / 2 - bh / 2)))
    c.info["fan_radii"] = {k: (round(v, 2) if np.isfinite(v) else None) for k, v in radii.items()}
    return c


def leaf_port(top_ref: dict, sid: str, leaf: str, p: str) -> np.ndarray:
    """Port of a stage leaf in top coordinates (stage instances sit at the origin of the top)."""
    return np.round(np.array(top_ref[sid].cell.insts[leaf].ports[p].center, float), 3)
