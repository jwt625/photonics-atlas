"""Build the reconstructed layout of the Murakowski et al. 2024 silicon AWG (passive die of Fig. 8).

Run from the repository root (the slug has hyphens, so this is a script, not a module):
    uv run python pic_layouts/chips/murakowski2024-si-awg/build.py [--out outputs/layout.gds]
--out is relative to the chip folder; arms.csv is written next to the GDS.

Hierarchy (instance names = netlist ids):
  murakowski2024_si_awg (top)
    star_in   sc_in (slab star coupler, 1 x 127), input_wg (input waveguide below the slab, drawn as far as visible)
    row01 .. row11   spiral_kNNN (delay spiral per arm), wg_in_kNNN / wg_out_kNNN (arm routes)
    star_out  sc_out (slab star coupler, 127 x 51)
    pd_bus    wg_pd_NN (the 51 output waveguides from the output slab to the photodiode sites)
    logos     logo_nasa, logo_psi, logo_sandia, logo_jpl
Arm k route: input slab port -> left bundle lane -> band above its row, stepping down after each disc so that the
lowest track meets the next disc's topmost point -> spiral (input port at the top, output port at the bottom, both
tangent to the bands) -> band below the row, joining on the top track -> right bundle lane -> output slab port.
Arm lengths L_k = L0 + k dL with dL = c / (ng FSR); each spiral's inner radius is solved so its arm hits L_k exactly.
Where a band needs more room than the measured rims leave, the rims involved are reduced (reported per row).
"""

from __future__ import annotations

import argparse
import csv
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
for p in (str(REPO), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import gdsfactory as gf  # noqa: E402
import numpy as np  # noqa: E402
import plan  # noqa: E402
import yaml  # noqa: E402
from cells import logos, spiral, star_coupler  # noqa: E402

from pic_layouts.harness import chipcfg  # noqa: E402

C0 = 299792458.0
TOP = "murakowski2024_si_awg"


def _clean(pts: list[tuple[float, float]]) -> np.ndarray:
    """Drop repeated and collinear points (smooth() needs real corners)."""
    a = [np.asarray(pts[0], float)]
    for q in pts[1:]:
        q = np.asarray(q, float)
        if np.hypot(*(q - a[-1])) > 1e-6:
            a.append(q)
    out = [a[0]]
    for i in range(1, len(a) - 1):
        u, v = a[i] - out[-1], a[i + 1] - a[i]
        if abs(u[0] * v[1] - u[1] * v[0]) > 1e-9 * np.hypot(*u) * np.hypot(*v):
            out.append(a[i])
    out.append(a[-1])
    return np.array(out)


def _yaml(name: str) -> dict:
    return yaml.safe_load((HERE / "config" / name).read_text(encoding="utf-8"))


def band_pitches(bands: dict, cfg: dict) -> tuple[dict[int, float], dict[int, float], dict[str, str]]:
    """Per-line pitch (px) of the input stack (left end) and output stack (right end)."""
    pin, pout, src = {}, {}, {}
    fb = float(cfg["fallback_pitch_px"])
    for ln in bands["lines"]:
        li = ln["line"]
        for side, dst in (("left", pin), ("right", pout)):
            e = ln.get(side)
            if e is None:
                continue
            if e.get("pitch_px") is not None and e.get("samples", 0) >= cfg["min_samples"]:
                dst[li] = float(e["pitch_px"])
                src[f"{li}{side[0]}"] = "measured"
            else:
                dst[li] = fb
                src[f"{li}{side[0]}"] = "fallback"
    return pin, pout, src


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="outputs/layout.gds")
    args = ap.parse_args()
    cfg = chipcfg.use(HERE)
    fr = cfg.frame
    s = cfg.um_per_px()
    awg = _yaml("awg.yaml")
    dz, xsc, bu, bd, sp, st, ob = (awg[k] for k in ("design", "xsection", "bundles", "bands", "spiral",
                                                     "star_couplers", "output_bus"))
    strip = _yaml("strip.yaml")
    WG = cfg.layer("WG")
    w = float(xsc["wg_width_um"])
    rb = float(xsc["bend_radius_um"])
    pitch_s = float(bu["pitch_px"]) * s                 # spiral pitch tied to the bundle pitch
    pin_px, pout_px, pitch_src = band_pitches(_yaml("bands.yaml"), bd)
    pin = {k: v * s for k, v in pin_px.items()}
    pout = {k: v * s for k, v in pout_px.items()}
    jog_min, jog_slope, margin = float(bd["jog_min_len_um"]), float(bd["jog_max_slope"]), float(bd["margin_um"])
    arms = plan.arms()
    by_row = {r: sorted((a for a in arms if a["row"] == r), key=lambda a: a["j"]) for r in range(1, 12)}

    def y_um(ypx: float) -> float:
        return fr.px_to_um(0, ypx)[1]

    def x_um(xpx: float) -> float:
        return fr.px_to_um(xpx, 0)[0]

    def lane_x(side: str, lane: int) -> float:
        if side == "L":
            return x_um(bu["left_outer_x_px"] + bu["pitch_px"] * (lane + 0.5))
        return x_um(bu["right_outer_x_px"] - bu["pitch_px"] * (lane + 0.5))

    # ---- discs: measured centres and rims; neighbours in a row that overlap give up half the overlap each --------
    gap_min = 2.0                                        # [assumed] um between neighbouring spiral rims
    for a in arms:
        a["xc"], a["yc"] = fr.px_to_um(a["x_px"], a["y_px"])
        a["r_meas_um"] = a["r_px"] * s
        a["r_out_um"] = a["r_meas_um"]
    for r in range(1, 12):
        for a, b in zip(by_row[r], by_row[r][1:], strict=False):
            over = a["r_out_um"] + b["r_out_um"] + gap_min - (b["xc"] - a["xc"])
            if over > 0:
                a["r_out_um"] -= over / 2
                b["r_out_um"] -= over / 2
    for a in arms:
        a["hclip_px"] = (a["r_meas_um"] - a["r_out_um"]) / s

    def ports(a: dict) -> tuple[tuple[float, float], tuple[float, float]]:
        (o1x, o1y), (o2x, o2y) = spiral.port_xy(a["r_out_um"], pitch_s)
        return (a["xc"] + o1x, a["yc"] + o1y), (a["xc"] + o2x, a["yc"] + o2y)

    def jog_len(d: float) -> float:
        return max(jog_min, abs(d) / jog_slope)

    # ---- band room: reduce rims until every band fits between its two disc rows ------------------------------------
    xs_grid = np.arange(x_um(140.0), x_um(1675.0), 4.0)

    def circle_env(row: list[dict], x: float, side: str, skip: int | None = None) -> tuple[float, int | None]:
        best, who = (math.inf if side == "lower" else -math.inf), None
        for i, a in enumerate(row):
            if i == skip:
                continue
            dx = x - a["xc"]
            if abs(dx) < a["r_out_um"]:
                h = math.sqrt(a["r_out_um"] ** 2 - dx * dx)
                v = a["yc"] - h if side == "lower" else a["yc"] + h
                if (side == "lower" and v < best) or (side == "upper" and v > best):
                    best, who = v, i
        return best, who

    def line_need(li: int) -> dict[int, float]:
        """Required rim reduction (um) per arm k for band `li` (between rows li - 1 above and li below)."""
        A = by_row.get(li - 1, [])                          # outputs of row li - 1 run in this band
        B = by_row.get(li, [])                              # inputs of row li run in this band
        need: dict[int, float] = {}

        def add(a: dict, d: float) -> None:
            need[a["k"]] = max(need.get(a["k"], 0.0), d + margin)
        pB = [ports(a)[0] for a in B]
        pA = [ports(a)[1] for a in A]
        TB = [p[1] for p in pB]
        XiB = [p[0] for p in pB]
        BA = [p[1] for p in pA]
        XoA = [p[0] for p in pA]
        JiB = [(XiB[i] + XiB[i + 1]) / 2 for i in range(len(B) - 1)]
        JoA = [(XoA[i] + XoA[i + 1]) / 2 for i in range(len(A) - 1)]
        JlB = [jog_len(TB[i + 1] - TB[i] - pin.get(li, 0)) for i in range(len(B) - 1)]
        JlA = [jog_len(BA[i + 1] - BA[i] - pout.get(li, 0)) for i in range(len(A) - 1)]
        for x in xs_grid:
            top_in = low_in = None
            si = so = None
            if B and x <= XiB[-1]:
                pi = pin[li]
                si = int(np.searchsorted(JiB, x))
                cand = [si] + [i + 1 for i in range(len(JiB)) if abs(x - JiB[i]) < JlB[i] / 2 + rb and i + 1 != si] \
                    + [i for i in range(len(JiB)) if abs(x - JiB[i]) < JlB[i] / 2 + rb and i != si]
                top_in = max(TB[c] + (len(B) - 1 - c) * pi for c in cand if c < len(B))
                low_in = TB[si] if x <= XiB[si] else TB[si] + pi
            low_out = high_out = None
            if A and x >= XoA[0]:
                po = pout[li]
                so = int(np.searchsorted(JoA, x))
                cand = [so] + [i + 1 for i in range(len(JoA)) if abs(x - JoA[i]) < JlA[i] / 2 + rb and i + 1 != so] \
                    + [i for i in range(len(JoA)) if abs(x - JoA[i]) < JlA[i] / 2 + rb and i != so]
                low_out = min(BA[c] - c * po for c in cand if c < len(A))
                high_out = BA[so] if x >= XoA[so] else BA[so] - po
            if top_in is not None:
                dup, wa = circle_env(A, x, "lower")
                if wa is not None and top_in + pin[li] > dup:
                    d = top_in + pin[li] - dup
                    add(B[si], d / 2)
                    add(A[wa], d / 2)
                ddn, wb = circle_env(B, x, "upper", skip=si)
                if wb is not None and ddn + pin[li] > low_in:
                    add(B[wb], ddn + pin[li] - low_in)
            if low_out is not None:
                ddn, wb = circle_env(B, x, "upper")
                if wb is not None and ddn + pout[li] > low_out:
                    d = ddn + pout[li] - low_out
                    add(A[so], d / 2)
                    add(B[wb], d / 2)
                dup, wa = circle_env(A, x, "lower", skip=so)
                if wa is not None and high_out + pout[li] > dup:
                    add(A[wa], high_out + pout[li] - dup)
            if top_in is not None and low_out is not None:
                gap = 0.5 * (pin[li] + pout[li])
                if top_in + gap > low_out:
                    d = top_in + gap - low_out
                    add(B[si], d / 2)
                    add(A[so], d / 2)
        return need

    by_k = {a["k"]: a for a in arms}
    n_iter = 0
    while True:
        need: dict[int, float] = {}
        for li in range(1, 13):
            for k, d in line_need(li).items():
                need[k] = max(need.get(k, 0.0), d)
        if not need or max(need.values()) < 1e-3:
            break
        for k, d in need.items():
            by_k[k]["r_out_um"] -= d
        n_iter += 1
        if n_iter >= 40:
            raise SystemExit("band room did not converge")
    for a in arms:
        a["clip_px"] = (a["r_meas_um"] - a["r_out_um"]) / s

    # ---- star couplers ------------------------------------------------------------------------------------------
    slab_px = st["right_output_face_px"][1] - st["right_neck_px"][1]
    L_slab = slab_px * s

    def make_star(name: str, n_io: int, io_first: bool) -> gf.Component:
        return star_coupler.star_coupler(
            name, plan.N_ARMS, n_io, st["array_pitch_um"], st["output_pitch_um"], L_slab,
            st["taper_length_um"], st["taper_width_um"], w, st["io_stub_um"], WG, io_first)

    star_in = gf.Component(name="star_in")
    sc_in = star_in.add_ref(make_star("star_coupler_1x127", 1, True), name="sc_in")
    sc_in.move(fr.px_to_um(*st["left_neck_px"]))
    p_in0 = np.array(sc_in.ports["o1"].center)
    in_len = p_in0[1] - y_um(st["input_end_px"][1])
    stub = gf.path.extrude(gf.path.straight(length=in_len), width=w, layer=WG)
    stub.name = "straight_input_waveguide"
    inp = star_in.add_ref(stub, name="input_wg")
    inp.connect("o2", sc_in.ports["o1"])
    star_out = gf.Component(name="star_out")
    sc_out = star_out.add_ref(make_star("star_coupler_127x51", plan.N_OUT, False), name="sc_out")
    sc_out.move(fr.px_to_um(*st["right_neck_px"]))

    # ---- arm routes -----------------------------------------------------------------------------------------------
    yft = y_um(bu["fan_top_y_px"])
    lead = float(st["fan_lead_um"])
    for r in range(1, 12):
        row = by_row[r]
        P1 = [ports(a)[0] for a in row]
        P2 = [ports(a)[1] for a in row]
        n = len(row)
        pi, po = pin[r], pout[r + 1]
        T = [p[1] for p in P1]
        Bm = [p[1] for p in P2]
        Ji = [(P1[i][0] + P1[i + 1][0]) / 2 for i in range(n - 1)]
        Jo = [(P2[i][0] + P2[i + 1][0]) / 2 for i in range(n - 1)]
        for j, a in enumerate(row):
            # input: lane -> band (segment 0 at the first disc's top) -> steps -> disc j's top port
            pf = np.array(sc_in.ports[a["sc_in_port"]].center)
            ang = math.radians(sc_in.ports[a["sc_in_port"]].orientation)
            q = pf + lead * np.array([math.cos(ang), math.sin(ang)])
            xl = lane_x("L", a["lane"])
            pts = [tuple(pf), tuple(q), (xl, yft), (xl, T[0] + j * pi)]
            for sg in range(j):
                y0, y1 = T[sg] + (j - sg) * pi, T[sg + 1] + (j - sg - 1) * pi
                jl = jog_len(y1 - y0)
                pts += [(Ji[sg] - jl / 2, y0), (Ji[sg] + jl / 2, y1)]
            pts.append(P1[j])
            a["path_in"] = gf.path.smooth(_clean(pts), radius=rb, bend=gf.path.arc)
            # output: disc j's bottom port -> top track of the band below -> steps -> right lane -> output slab port
            pts = [P2[j]]
            for sg in range(j, n - 1):
                y0, y1 = Bm[sg] - (sg - j) * po, Bm[sg + 1] - (sg + 1 - j) * po
                jl = jog_len(y1 - y0)
                pts += [(Jo[sg] - jl / 2, y0), (Jo[sg] + jl / 2, y1)]
            ylast = Bm[n - 1] - (n - 1 - j) * po
            xr = lane_x("R", a["lane"])
            pf2 = np.array(sc_out.ports[a["sc_out_port"]].center)
            ang2 = math.radians(sc_out.ports[a["sc_out_port"]].orientation)
            q2 = pf2 + lead * np.array([math.cos(ang2), math.sin(ang2)])
            pts += [(xr, ylast), (xr, yft), tuple(q2), tuple(pf2)]
            a["path_out"] = gf.path.smooth(_clean(pts), radius=rb, bend=gf.path.arc)
            a["route_um"] = a["path_in"].length() + a["path_out"].length()

    # ---- arm lengths: L_k = L0 + k dL; L0 from the measured dark-centre radius ---------------------------------
    dL = C0 / (float(dz["group_index"]) * float(dz["fsr_ghz"]) * 1e9) * 1e6
    r_in_meas = float(sp["inner_radius_px"]) * s
    r_in_min = float(sp["min_inner_radius_um"])

    def median_rin(L0: float) -> float:
        return statistics.median(spiral.solve_inner_radius(a["r_out_um"], pitch_s, L0 + a["k"] * dL - a["route_um"],
                                                           r_in_min)[0] for a in arms)

    lo, hi = 0.0, 300000.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if median_rin(mid) > r_in_meas:
            lo = mid
        else:
            hi = mid
    L0 = round(0.5 * (lo + hi), 1)
    status_count: dict[str, int] = {}
    for a in arms:
        a["L_um"] = L0 + a["k"] * dL
        a["S_target_um"] = a["L_um"] - a["route_um"]
        a["r_in_um"], a["status"] = spiral.solve_inner_radius(a["r_out_um"], pitch_s, a["S_target_um"], r_in_min)
        status_count[a["status"]] = status_count.get(a["status"], 0) + 1

    # ---- assembly --------------------------------------------------------------------------------------------------
    blocks: dict[int, gf.Component] = {r: gf.Component(name=f"row{r:02d}") for r in range(1, 12)}
    for a in arms:
        blk = blocks[a["row"]]
        pts = spiral.points(a["r_out_um"], a["r_in_um"], pitch_s, float(sp["angle_step_deg"]))
        short = a["S_target_um"] - float(np.hypot(*np.diff(pts, axis=0).T).sum())
        a["r_in_um"], a["status"] = spiral.solve_inner_radius(a["r_out_um"], pitch_s, a["S_target_um"] + short,
                                                              r_in_min)
        cell = spiral.spiral_double(f"spiral_double_arm{a['k'] + 1:03d}", a["r_out_um"], a["r_in_um"], pitch_s, w,
                                    WG, float(sp["angle_step_deg"]))
        a["S_drawn_um"] = cell.info["length_um"]
        ref = blk.add_ref(cell, name=a["spiral"])
        ref.move((a["xc"], a["yc"]))
        for key, pth in (("wg_in", a["path_in"]), ("wg_out", a["path_out"])):
            rc = gf.path.extrude(pth, width=w, layer=WG)
            rc.name = f"route_{key[3:]}_arm{a['k'] + 1:03d}"
            a[key + "_ref"] = blk.add_ref(rc, name=a[key])
        d = np.hypot(*(np.array(a["wg_in_ref"].ports["o2"].center) - np.array(ref.ports["o1"].center)))
        assert d < 2e-3, (a["k"], "wg_in/spiral seam", d)
        d = np.hypot(*(np.array(a["wg_out_ref"].ports["o1"].center) - np.array(ref.ports["o2"].center)))
        assert d < 2e-3, (a["k"], "wg_out/spiral seam", d)
        blk.add_port(f"o_in_k{a['k']:03d}", port=a["wg_in_ref"].ports["o1"])
        blk.add_port(f"o_out_k{a['k']:03d}", port=a["wg_out_ref"].ports["o2"])
        star_in.add_port(f"o_k{a['k']:03d}", port=sc_in.ports[a["sc_in_port"]])
        star_out.add_port(f"o_k{a['k']:03d}", port=sc_out.ports[a["sc_out_port"]])

    # ---- output waveguides to the photodiode sites -------------------------------------------------------------------
    sites = strip["sites"]
    bus = strip["bus"]
    p_bus = float(bus["thickness_px"]["slope_per_waveguide"])
    y_bus0 = float(bus["top_px"]) + 0.5 * (float(bus["thickness_px"]["intercept"]) + p_bus)   # centre of track 0
    pd_bus = gf.Component(name="pd_bus")
    fx0, fx1 = ob["fan_x_px"]
    pd_routes = []
    for i in range(plan.N_OUT):
        port = sc_out.ports[f"o{plan.N_ARMS + 1 + i}"]
        p0 = np.array(port.center)
        ang = math.radians(port.orientation)
        p0b = p0 + float(ob["lead_um"]) * np.array([math.cos(ang), math.sin(ang)])
        xf = x_um(fx0 + (fx1 - fx0) * i / (plan.N_OUT - 1))
        yf = y_um(ob["fan_y_px"])
        yb = y_um(y_bus0 + p_bus * i)
        xs_ = x_um(sites["x0_px"] + sites["pitch_px"] * i)
        ys = y_um(sites["y_px"])
        pth = gf.path.smooth(_clean([tuple(p0), tuple(p0b), (xf, yf), (xf, yb), (xs_, yb), (xs_, ys)]), radius=rb,
                             bend=gf.path.arc)
        rc = gf.path.extrude(pth, width=w, layer=WG)
        rc.name = f"route_pd_{i + 1:02d}"
        rr = pd_bus.add_ref(rc, name=f"wg_pd_{i:02d}")
        pd_bus.add_port(f"o_in_{i:02d}", port=rr.ports["o1"])
        star_out.add_port(f"o_pd_{i:02d}", port=port)
        pd_routes.append(pth.length())

    # ---- logos --------------------------------------------------------------------------------------------------
    logo_blk = gf.Component(name="logos")
    lay = {"LOGO": cfg.layer("LOGO"), "LOGO_ACCENT": cfg.layer("LOGO_ACCENT")}
    for name, c in logos.logo_cells(_yaml("logos.yaml"), lay, lambda x, y: fr.px_to_um(x, y)).items():
        logo_blk.add_ref(c, name=name)

    top = gf.Component(name=TOP)
    top.add_ref(star_in, name="star_in")
    for r in range(1, 12):
        top.add_ref(blocks[r], name=f"row{r:02d}")
    top.add_ref(star_out, name="star_out")
    top.add_ref(pd_bus, name="pd_bus")
    top.add_ref(logo_blk, name="logos")
    x0, y0, x1, y1 = fr.bbox_px_to_um(cfg.die_bbox_px())
    top.add_polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer=cfg.layer("DIE"))
    out = HERE / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    top.write_gds(out)

    # ---- report ----------------------------------------------------------------------------------------------------
    with (out.parent / "arms.csv").open("w", newline="", encoding="utf-8") as f:
        cols = ["k", "row", "j", "x_px", "y_px", "r_px", "r_meas_um", "r_out_um", "clip_px", "r_in_um", "route_um",
                "S_target_um", "S_drawn_um", "L_um", "status"]
        wr = csv.writer(f)
        wr.writerow(["arm"] + cols[1:])
        for a in arms:
            wr.writerow([a["k"] + 1] + [round(a[c], 3) if isinstance(a[c], float) else a[c] for c in cols[1:]])
    total = sum(a["L_um"] for a in arms)
    rin = [a["r_in_um"] / s for a in arms]
    print(f"um_per_px {s}; dL {dL:.2f} um (adjacent delay {1e3 / dz['fsr_ghz']:.3f} ps); L0 {L0 / 1e3:.3f} mm; "
          f"span {126 * dL / 1e4:.2f} cm ({126 / dz['fsr_ghz']:.3f} ns); total arms {total / 1e6:.3f} m")
    print(f"spiral pitch {pitch_s:.3f} um; inner radius px median {statistics.median(rin):.2f} "
          f"range {min(rin):.2f}-{max(rin):.2f}; status {status_count}")
    print("band pitch px in:", {k: round(v, 2) for k, v in pin_px.items()}, "out:",
          {k: round(v, 2) for k, v in pout_px.items()})
    print("band pitch source:", pitch_src)
    print(f"band room iterations {n_iter}; rim reduction px per row (max):",
          {r: round(max(a["clip_px"] for a in by_row[r]), 2) for r in range(1, 12)})
    print("neighbour clip px per row (max):", {r: round(max(a["hclip_px"] for a in by_row[r]), 2) for r in range(1, 12)})
    print(f"slab length {slab_px} px = {L_slab:.1f} um; input waveguide {in_len:.1f} um; "
          f"output waveguides {min(pd_routes) / 1e3:.2f}-{max(pd_routes) / 1e3:.2f} mm")
    print("max |S_drawn - S_target| um:", round(max(abs(a["S_drawn_um"] - a["S_target_um"]) for a in arms), 3))
    print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
