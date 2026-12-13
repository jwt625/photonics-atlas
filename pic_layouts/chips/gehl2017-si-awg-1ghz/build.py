"""Top assembly of the Gehl et al. 2017 1 GHz silicon AWG (Optics Express 25, 6320) -> outputs/layout.gds.

Hierarchy (instance names = netlist ids):
  gehl2017_si_awg_1ghz (top; DIE outline)
    star_in    sc_in (input star coupler, 11 x 35)
    arms_hi    arm18 .. arm35 (rows 0-17, phase shifters 18-35)
    arms_lo    arm01 .. arm17 (rows 18-34, phase shifters 1-17)
                 armNN: wg_in_aNN, sb_l_aNN, rib_l_aNN, ps_aNN, rib_r_aNN, sb_r_aNN, wg_out_aNN
    star_out   sc_out (output star coupler, 35 x 11)
    dc         pad_t01 .. pad_t20, pad_b01 .. pad_b20; run_a01 .. run_a35 (signal row runs from beyond the inset (b)
               window to the column edge), sec_a01 .. sec_a35 (wedge sector and pad riser of each signal),
               grun_a01 .. grun_a35 (ground row runs, likewise), gsec_lo, gsec_hi (ground sector and riser). The joints from the leads to the runs (sjoint_aNN,
               gjoint_aNN), the paths from the column edges to the wedges (sigline_aNN) and the two common ground
               traces (gnd_lo, gnd_hi) are withheld netlist parts: not drawn.
Net labels (sig_aNN, gnd_lo, gnd_hi) are held by the top cell: each net spans the arms and dc, and its lead-end label
sits on phase-shifter metal.
Seams (checked here): every arm's o1 / o2 on its star array port; every phase-shifter lead port where plan.py puts it;
every wedge sector one M2 piece. The routes reach 5 nm into the star tapers (angled seams merge on the 1 nm grid).
Geometry: plan.py (arm lengths exactly L_0 - k dL; scale from config/scale.yaml; picture tilt rotation_deg).

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/gehl2017-si-awg-1ghz build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import checks, chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "gehl2017_si_awg_1ghz"


def _seam(a, b, what: str, tol: float = 1e-3) -> None:
    if np.hypot(a[0] - b[0], a[1] - b[1]) > tol:
        raise ValueError(f"seam {what}: {np.round(a, 4)} != {np.round(b, 4)}")


def _clean(pts: list[np.ndarray]) -> list[np.ndarray]:
    out = [np.asarray(pts[0], float)]
    for q in pts[1:]:
        q = np.asarray(q, float)
        if np.hypot(*(q - out[-1])) > 1e-6:
            out.append(q)
    return out


def _label_at(pts: list[np.ndarray], from_end: bool, d: float = 3.0) -> tuple[float, float]:
    p = pts[::-1] if from_end else pts
    u = (p[1] - p[0]) / np.hypot(*(p[1] - p[0]))
    q = p[0] + u * min(d, 0.5 * float(np.hypot(*(p[1] - p[0]))))
    return float(q[0]), float(q[1])


def build() -> gf.Component:
    cfg = chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from . import plan as plan_mod
    from .cells import common, rib, route, switchback
    from .cells.pad import pad
    from .cells.star_coupler import star_coupler

    p = plan_mod.Plan(cfg.um_per_px())
    a0, a34 = p.arms[0], p.arms[-1]
    print(f"s = {p.s} um/px: L_0 = {a0.length / 1e4:.4f} cm, dL = {p.dL:.2f} um, shortest {a34.length / 1e4:.4f} cm")
    top = gf.Component(name=TOP)
    fr = cfg.frame
    (dx0, dx1), (dy0, dy1) = cfg.scale["die_px"]["x"], cfg.scale["die_px"]["y"]
    cx, cy = fr.px_to_um((dx0 + dx1) / 2, (dy0 + dy1) / 2)            # die centre, measured on the raw picture
    hx, hy = (dx1 - dx0) * p.s / 2, (dy1 - dy0) * p.s / 2
    common.add_region(top, common.region([common.box(cx - hx, cy - hy, cx + hx, cy + hy)]), "DIE")

    # star couplers
    stars = {}
    for side, xy in (("in", p.star_in_xy), ("out", p.star_out_xy)):
        blk = gf.Component(name=f"star_{side}")
        r = blk.add_ref(star_coupler(), name=f"sc_{side}")
        r.move(tuple(xy))
        for a in p.arms:
            m = a.m_in if side == "in" else a.m_out
            blk.add_port(f"o_a{a.n:02d}", port=r.ports[f"oa{m + 1:02d}"])
            want, _ = p.star_port(side, m)
            _seam(np.array(r.ports[f"oa{m + 1:02d}"].center), want, f"star {side} port {m}")
        for q in range(len(p.star_io_local)):
            blk.add_port(f"o_io{q + 1:02d}", port=r.ports[f"oi{q + 1:02d}"])
        stars[side] = top.add_ref(blk, name=f"star_{side}")

    # arms
    ps_cells = {}
    blocks = {"arms_hi": gf.Component(name="arms_hi"), "arms_lo": gf.Component(name="arms_lo")}
    ps_ports: dict[tuple[int, str], np.ndarray] = {}
    for a in p.arms:
        nn = f"a{a.n:02d}"
        arm = gf.Component(name=f"arm{a.n:02d}")
        wi = arm.add_ref(route.route_cell(f"wg_in_{nn}", a.route_in, a.rin_min, overlap=(0.005, 0.0)),
                         name=f"wg_in_{nn}")
        sbl = arm.add_ref(switchback.switchback(f"sb_l_{nn}", a.w_l, "l"), name=f"sb_l_{nn}")
        sbl.move((a.x_il, a.y_rib))
        xw, xe = p.ps_faces(a)
        rl = arm.add_ref(rib.rib_section(f"rib_l_{nn}", xw - a.x_il, "start"), name=f"rib_l_{nn}")
        rl.move((a.x_il, a.y_rib))
        lead = p.lead_um(a)
        if lead not in ps_cells:       # the inset (b) leads; shorter only where a wedge base is near (rows 0 and 34)
            ps_cells[lead] = rib.phase_shifter() if lead == -float(common.params("phase_shifter")["port_y_um"]) \
                else rib.phase_shifter_lead(lead)
        ps = arm.add_ref(ps_cells[lead], name=f"ps_{nn}")
        if a.ps_rot:
            ps.dmirror_y(0)
        ps.move((a.x_ps, a.y_rib))
        rr = arm.add_ref(rib.rib_section(f"rib_r_{nn}", a.x_ir - xe, "end"), name=f"rib_r_{nn}")
        rr.move((xe, a.y_rib))
        sbr = arm.add_ref(switchback.switchback(f"sb_r_{nn}", a.w_r, "r"), name=f"sb_r_{nn}")
        sbr.move((a.x_ir, a.y_rib))
        wo = arm.add_ref(route.route_cell(f"wg_out_{nn}", a.route_out, a.rout_min, overlap=(0.0, 0.005)),
                         name=f"wg_out_{nn}")
        for u, v, what in ((wi.ports["o2"], sbl.ports["o1"], "wg_in/sb_l"), (sbl.ports["o2"], rl.ports["o1"], "sb_l/rib_l"),
                           (rl.ports["o2"], ps.ports["o1"], "rib_l/ps"), (ps.ports["o2"], rr.ports["o1"], "ps/rib_r"),
                           (rr.ports["o2"], sbr.ports["o1"], "rib_r/sb_r"), (sbr.ports["o2"], wo.ports["o1"], "sb_r/wg_out")):
            _seam(np.array(u.center), np.array(v.center), f"arm {a.n} {what}")
        for e in ("e1", "e2"):
            want = p.ps_port(a, e)
            _seam(np.array(ps.ports[e].center), want, f"arm {a.n} ps {e}")
            ps_ports[(a.k, e)] = want
        arm.add_port("o1", port=wi.ports["o1"])
        arm.add_port("o2", port=wo.ports["o2"])
        arm.info["length_um"] = round(a.length, 3)
        blk = blocks["arms_hi" if a.ps_rot else "arms_lo"]
        r = blk.add_ref(arm, name=f"arm{a.n:02d}")
        blk.add_port(f"o_in_{nn}", port=r.ports["o1"])
        blk.add_port(f"o_out_{nn}", port=r.ports["o2"])
    for name, blk in blocks.items():
        r = top.add_ref(blk, name=name)
        for a in p.arms:
            if f"o_in_a{a.n:02d}" in r.ports:
                _seam(np.array(r.ports[f"o_in_a{a.n:02d}"].center), np.array(stars["in"].ports[f"o_a{a.n:02d}"].center),
                      f"arm {a.n} input")
                _seam(np.array(r.ports[f"o_out_a{a.n:02d}"].center),
                      np.array(stars["out"].ports[f"o_a{a.n:02d}"].center), f"arm {a.n} output")

    # d.c. wiring
    tr = common.params("trace")
    tw, gap = float(tr["width_um"]), float(tr["gap_um"])
    dbu = gf.kcl.dbu
    pc = common.params("pad")
    dc = gf.Component(name="dc")
    for row, tag in (("top", "t"), ("bottom", "b")):
        ys = pc[f"{row}_y_px"]
        h = (ys[1] - ys[0]) * p.s
        wpad = float(pc["width_px"]) * p.s
        for i, cen in enumerate(p.pad_centres(row)):
            r = dc.add_ref(pad(round(wpad, 3), round(h, 3), row), name=f"pad_{tag}{i + 1:02d}")
            r.move(tuple(cen))
            _seam(np.array(r.ports["e1"].center), p.pad_port(row, i), f"pad {tag}{i + 1}")
    # wedge sectors (shrunk by half the gap) and risers, per net
    sector: dict = {}
    riser: dict = {}
    riser_lbl: dict = {}
    for w in p.wedges.values():
        for i, (net, _j) in enumerate(w.nets):
            sector[net] = common.region([w.to_gds(w.sector(i))]).sized(-round(gap / 2 / dbu))
            riser[net] = common.region([w.to_gds(w.riser(i))])
            riser_lbl[net] = p.riser_label(net)
    keepout = {net: sum((sector[m] for m in sector if m != net), kdb.Region()).sized(round(gap / dbu))
               for net in sector}

    def wedge_part(net) -> kdb.Region:
        return (sector[net] + (riser[net] - keepout[net])).merged()

    def run_ports(c: gf.Component, pts: list[np.ndarray]) -> None:
        """Electrical ports of a row run: e1 at its start beyond the inset (b) window (the withheld joint from the
        lead), e2 where it stops at the column edge (the path on is withheld)."""
        for nm, q, u in (("e1", pts[0], pts[0] - pts[1]), ("e2", pts[-1], pts[-1] - pts[-2])):
            c.add_port(nm, center=(float(q[0]), float(q[1])), width=tw, orientation=0 if u[0] > 0 else 180,
                       layer=common.layer("M2"), port_type="electrical")

    def lead_label(a, net: str, which: str) -> None:
        """Net label 1 um inside a phase-shifter lead end (the lead metal belongs to the phase-shifter cell)."""
        q = ps_ports[(a.k, which)]
        checks.net_label(top, net, (float(q[0]), float(q[1]) + (-1.0 if a.ps_rot else 1.0)))

    def neck_port(c: gf.Component, net) -> None:
        """Electrical port where the withheld line meets the sector (its neck on the wedge base): a sector cut off
        its riser or deleted then leaves an open or missing terminal."""
        w, i = p.wedge_of(net)
        q = w.gds(w.slots[i], gap / 2)
        c.add_port("e1", center=(float(q[0]), float(q[1])), width=3.0, orientation=270 if w.sy > 0 else 90,
                   layer=common.layer("M2"), port_type="electrical")

    n_tr = 0
    for k, _row, _i, pts in p.signal_traces():
        a = p.arms[k]
        nn = f"a{a.n:02d}"
        pts = _clean(pts)
        c = gf.Component(name=f"run_{nn}")
        common.add_region(c, common.region([common.path_polygon(pts, tw)]), "M2")
        run_ports(c, pts)
        dc.add_ref(c, name=f"run_{nn}")
        checks.net_label(top, f"sig_{nn}", _label_at(pts, False))
        lead_label(a, f"sig_{nn}", p.sig_port(a))
        c = gf.Component(name=f"sec_{nn}")
        reg = wedge_part(k)
        if reg.count() != 1:
            raise ValueError(f"sec_{nn}: {reg.count()} pieces")
        common.add_region(c, reg, "M2")
        neck_port(c, k)
        dc.add_ref(c, name=f"sec_{nn}")
        checks.net_label(top, f"sig_{nn}", riser_lbl[k])
        n_tr += 1
    for net in ("gnd_lo", "gnd_hi"):
        for k, ln in p.ground_runs(net):
            a = p.arms[k]
            c = gf.Component(name=f"grun_a{a.n:02d}")
            common.add_region(c, common.region([common.path_polygon(ln, tw)]), "M2")
            run_ports(c, ln)
            dc.add_ref(c, name=f"grun_a{a.n:02d}")
            checks.net_label(top, net, _label_at(ln, False))
            lead_label(a, net, p.gnd_port(a))
        c = gf.Component(name=f"gsec_{net.split('_')[1]}")
        reg = wedge_part(net)
        if reg.count() != 1:
            raise ValueError(f"{c.name}: {reg.count()} pieces")
        common.add_region(c, reg, "M2")
        neck_port(c, net)
        dc.add_ref(c, name=c.name)
        checks.net_label(top, net, riser_lbl[net])
    top.add_ref(dc, name="dc")
    print(f"{len(p.arms)} arms, {n_tr} signal runs and wedge sectors, {len(p.arms)} ground runs, 2 ground sectors, "
          f"40 pads")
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
