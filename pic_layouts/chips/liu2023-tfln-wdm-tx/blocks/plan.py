"""Placement plan in GDS um, from config/placement.yaml (image px, measured) and config/cells.yaml (paper values).

Every anchor is converted through the chip frame (harness geom); nothing here is a new value. Rules:
- Rows: A centre of the bus and of the modulators measured; B centres 2.8 um below A [paper: p.4].
- One bend radius R = (modulator A row - bus B row) / 2 (the loop is a semicircle between them) [measured].
- Each mode (de)multiplexer ends at the measured end of L23 (line darkness drop where B ends; the mean of the bus and
  modulator rows) and starts L01 + L12 + L23 = 200 um before it [paper: p.4]. Between the loop / input bend tangent and
  the mode (de)multiplexer start the route runs straight, its last taper_length tapering into B.
- Filter MWG and FP cavity start a measured gap after the end of L23 (apodization-envelope fit, config/placement.yaml
  grating_gap_px), joined by a straight of width wa2.
- Grating couplers at their measured grating centres; routes run straight between bends and couplers.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache
from typing import Any

from pic_layouts.harness import chipcfg, geom

from ..cells.common import params
from ..cells.gc import grating_center_x

N_CH = 4  # channels [paper: p.3 Fig. 1(a)]


def _s(v: float) -> float:
    return round(float(v), 3)


@dataclass
class Channel:
    k: int
    tangent_x: float           # um, loop / input bend tangent
    mux_x: float               # um, start of both mode (de)multiplexers
    lead: float                # um, straight from the bend tangent to the mode (de)multiplexer start
    mux_end: float             # um, end of L23
    mwg_x0: float              # um, filter MWG start
    mwg_x1: float              # um, filter MWG end
    fp_x0: float
    fp_x1: float
    el_x0: float
    el_x1: float
    gc_in: tuple[float, float]      # grating centre (um)
    gc_thru: tuple[float, float]


@dataclass
class Plan:
    s: float
    y_bus: float               # bus A row (um)
    y_mod: float               # modulator A row (um)
    b_off: float               # B centre below A at the port (um)
    a_shift: float             # A right-end centre above A left-end centre: (wa2 - wa1) / 2
    wa1: float                 # A input width (um) [paper: p.4]
    wa2: float                 # A output width = grating width at the joint (um) [paper: p.4]
    wb1: float                 # B input width (um) [paper: p.4]
    radius: float
    mux_len: float
    taper_len: float
    gc_center_offset: float    # o1 to grating centre along the coupler axis
    el_top: float              # upper electrode outer edge y (um)
    el_bot: float              # lower electrode outer edge y (um)
    gap_d: float
    gc_out: tuple[float, float]
    gc_end: tuple[float, float]
    marks: list[tuple[float, float]]
    ch: list[Channel] = field(default_factory=list)


def _per_channel(d: dict[str, Any], key: str) -> list[Any]:
    v = d[key]
    if len(v) != N_CH:
        raise ValueError(f"placement.yaml channels.{key}: {len(v)} entries, expected {N_CH}")
    return list(v)


@cache
def plan() -> Plan:
    cfg = chipcfg.active()
    pl: dict[str, Any] = cfg.load("placement.yaml")
    mux = params("mux")
    mf = params("mwg_filter")
    mp = params("mwg_fp")
    rt = params("routing")
    el = params("electrode")
    for sec, key in ((mf, "periods"), (mp, "periods")):
        if len(sec[key]) != N_CH:
            raise ValueError(f"cells.yaml periods: {len(sec[key])} entries, expected {N_CH}")
    s = geom.um_per_px()
    b_off = mux["wa1"] / 2 + mux["wg1"] + mux["wb1"] / 2
    y_bus = geom.px_to_um(0, pl["rows"]["bus_a_y"])[1]
    y_mod = geom.px_to_um(0, pl["rows"]["mod_a_y"])[1]
    radius = ((y_bus - b_off) - y_mod) / 2
    mux_len = mux["L01"] + mux["L12"] + mux["L23"]
    lt = float(rt["taper_length"])
    gap_f = geom.len_px_to_um(pl["grating_gap_px"]["filter"])
    gap_m = geom.len_px_to_um(pl["grating_gap_px"]["modulator"])
    p = Plan(s=s, y_bus=_s(y_bus), y_mod=_s(y_mod), b_off=b_off, a_shift=(mux["wa2"] - mux["wa1"]) / 2,
             wa1=float(mux["wa1"]), wa2=float(mux["wa2"]), wb1=float(mux["wb1"]),
             radius=_s(radius), mux_len=mux_len, taper_len=lt, gc_center_offset=_s(grating_center_x()),
             el_top=_s(geom.px_to_um(0, pl["channels"]["electrode_y_top"])[1]),
             el_bot=_s(geom.px_to_um(0, pl["channels"]["electrode_y_bottom"])[1]), gap_d=float(el["gap_d"]),
             gc_out=tuple(_s(v) for v in geom.px_to_um(*pl["gc_output"])),
             gc_end=tuple(_s(v) for v in geom.px_to_um(*pl["gc_bus_end"])),
             marks=[tuple(_s(v) for v in geom.px_to_um(*m)) for m in pl["marks"]])
    chp = pl["channels"]
    tangent = _per_channel(chp, "tangent_x")
    end_bus = _per_channel(chp, "l23_end_x_bus")
    end_mod = _per_channel(chp, "l23_end_x_mod")
    el_x = _per_channel(chp, "electrode_x")
    gc_in = _per_channel(chp, "gc_input")
    gc_th = _per_channel(chp, "gc_through")
    for i in range(N_CH):
        tx = _s(geom.len_px_to_um(tangent[i]))
        mux_end = _s(geom.len_px_to_um((end_bus[i] + end_mod[i]) / 2))
        mux_x = _s(mux_end - mux_len)
        if mux_x - tx < lt:
            raise ValueError(f"channel {i + 1}: lead {mux_x - tx:.2f} um shorter than the taper")
        mwg_x0 = _s(mux_end + gap_f)
        mwg_len = int(mf["N"]) * float(mf["periods"][i])
        fp_x0 = _s(mux_end + gap_m)
        fp_len = 2 * int(mp["N"]) * float(mp["periods"][i]) + float(mp["Lwg"])
        ex0, ex1 = (geom.len_px_to_um(v) for v in el_x[i])
        p.ch.append(Channel(
            k=i + 1, tangent_x=tx, mux_x=mux_x, lead=_s(mux_x - tx), mux_end=mux_end, mwg_x0=mwg_x0,
            mwg_x1=_s(mwg_x0 + mwg_len), fp_x0=fp_x0, fp_x1=_s(fp_x0 + fp_len), el_x0=_s(ex0), el_x1=_s(ex1),
            gc_in=tuple(_s(v) for v in geom.px_to_um(*gc_in[i])),
            gc_thru=tuple(_s(v) for v in geom.px_to_um(*gc_th[i]))))
    return p
