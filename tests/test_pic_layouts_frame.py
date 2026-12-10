"""pic_layouts harness frame and picture rules: Frame rotation (rotation_deg), die_px required, picture size equal to
image_px, no full load of a huge picture without tiles, scoped Pillow pixel limit, render --picture, deskew copy,
enhancement, PDF vector scale bars, fitted layout preview. Synthetic pictures and configs in tmp_path. Skips when the
`layout` extra (klayout, gdstk) is not installed: `uv sync --extra layout --extra dev --inexact`."""

from __future__ import annotations

import importlib
import math
from pathlib import Path
from typing import Any

import numpy as np
import pytest

pytest.importorskip("klayout.db")
pytest.importorskip("gdstk")
Image = pytest.importorskip("PIL.Image")


def _mod(name: str) -> Any:
    return importlib.import_module(f"pic_layouts.harness.{name}")


def _write_chip(root: Path, *, w: int = 200, h: int = 100, s: float = 1.0, rotation: float | None = None,
                die: str | None = "x: [0, 200]\n  y: [0, 100]", picture: Path | None = None,
                tiles: Path | None = None) -> Path:
    cfg = root / "config"
    cfg.mkdir(parents=True, exist_ok=True)
    lines = [f"um_per_px: {s}", f"image_px: {{width: {w}, height: {h}}}"]
    if rotation is not None:
        lines.append(f"rotation_deg: {rotation}")
    if die is not None:
        lines.append("die_px: whole_image" if die == "whole_image" else f"die_px:\n  {die}")
    im = {}
    if picture is not None:
        im["path"] = str(picture)
    if tiles is not None:
        im["tiles"] = str(tiles)
    if im:
        lines.append("image: {" + ", ".join(f"{k}: {v}" for k, v in im.items()) + "}")
    (cfg / "scale.yaml").write_text("\n".join(lines) + "\n")
    (cfg / "render.yaml").write_text(
        "background: [0, 0, 0]\nclasses:\n  - {name: WG, layers: [[1, 0]], color: [255, 255, 255], alpha: 1.0}\n")
    return root


def _picture(path: Path, w: int, h: int, value: int = 0) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (w, h), (value, value, value)).save(path)
    return path


def _gds_rect(path: Path, corners_um: np.ndarray) -> Path:
    gdstk = importlib.import_module("gdstk")
    lib = gdstk.Library(unit=1e-6, precision=1e-9)
    c = lib.new_cell("top")
    c.add(gdstk.Polygon([tuple(p) for p in corners_um], layer=1, datatype=0))
    lib.write_gds(str(path))
    return path


# --- Frame ---------------------------------------------------------------------------------------------------------
def test_frame_rotation_zero_identical_to_plain_formulas() -> None:
    fr = _mod("chipcfg").Frame(0.37, 4013.0, 2977.0)
    assert fr.rotation_deg == 0.0
    rng = np.random.default_rng(1)
    pts = rng.uniform(-50, 4100, (20, 2))
    s, hh = 0.37, 2977.0
    for x, y in pts:
        assert fr.px_to_um(x, y) == (x * s, (hh - y) * s)
        assert fr.um_to_px(x, y) == (x / s, hh - y / s)
    assert np.array_equal(fr.pts_px_to_um(pts), np.column_stack([pts[:, 0] * s, (hh - pts[:, 1]) * s]))
    assert np.array_equal(fr.pts_um_to_px(pts), np.column_stack([pts[:, 0] / s, hh - pts[:, 1] / s]))
    x0, y0, x1, y1 = 812.3, 99.1, 17.7, 2000.5
    assert fr.bbox_px_to_um((x0, y0, x1, y1)) == (x1 * s, (hh - y1) * s, x0 * s, (hh - y0) * s)
    assert fr.bbox_um_to_px((x1, y0, x0, y1)) == (x1 / s, hh - y1 / s, x0 / s, hh - y0 / s)


def test_frame_rotation_known_point() -> None:
    fr = _mod("chipcfg").Frame(2.0, 200.0, 100.0, rotation_deg=90.0)
    # 90 deg CCW on screen about the centre (100, 50): a point right of the centre moves above it
    x, y = fr.px_to_um(150.0, 50.0)
    assert abs(x - 100.0 * 2) < 1e-9 and abs(y - (100.0 - 0.0) * 2) < 1e-9
    fr30 = _mod("chipcfg").Frame(1.0, 200.0, 100.0, rotation_deg=30.0)
    a = math.radians(30.0)
    dx, dy = 40.0, 10.0  # raw px offset from the centre (x right, y down)
    xr, yr = 100 + dx * math.cos(a) + dy * math.sin(a), 50 - dx * math.sin(a) + dy * math.cos(a)
    xu, yu = fr30.px_to_um(100 + dx, 50 + dy)
    assert abs(xu - xr) < 1e-9 and abs(yu - (100 - yr)) < 1e-9


def test_frame_rotation_round_trip_and_bbox() -> None:
    fr = _mod("chipcfg").Frame(0.7, 3000.0, 1200.0, rotation_deg=-3.25)
    rng = np.random.default_rng(2)
    pts = rng.uniform(0, 3000, (50, 2))
    back = fr.pts_um_to_px(fr.pts_px_to_um(pts))
    assert np.abs(back - pts).max() < 1e-9
    for x, y in pts[:10]:
        u = fr.px_to_um(x, y)
        assert np.allclose(fr.pts_px_to_um([(x, y)])[0], u, atol=1e-12, rtol=0)
        bx, by = fr.um_to_px(*u)
        assert abs(bx - x) < 1e-9 and abs(by - y) < 1e-9
    box = (100.0, 200.0, 900.0, 600.0)
    corners = fr.pts_px_to_um([(100, 200), (900, 200), (900, 600), (100, 600)])
    exp = (corners[:, 0].min(), corners[:, 1].min(), corners[:, 0].max(), corners[:, 1].max())
    assert np.allclose(fr.bbox_px_to_um(box), exp, atol=1e-9, rtol=0)
    assert fr.len_px_to_um(10.0) == 7.0 and fr.len_um_to_px(7.0) == 7.0 / 0.7


def test_rotation_from_scale_yaml(tmp_path: Path) -> None:
    cc = _mod("chipcfg")
    assert cc.ChipConfig(_write_chip(tmp_path / "a")).frame.rotation_deg == 0.0
    assert cc.ChipConfig(_write_chip(tmp_path / "b", rotation=0.063)).frame.rotation_deg == 0.063
    root = _write_chip(tmp_path / "c")
    with (root / "config" / "scale.yaml").open("a") as f:
        f.write("rotation_deg: {value: -1.5}\n")
    assert cc.ChipConfig(root).frame.rotation_deg == -1.5


# --- die_px -------------------------------------------------------------------------------------------------------
def test_die_px_required(tmp_path: Path) -> None:
    cc = _mod("chipcfg")
    with pytest.raises(KeyError, match="die_px"):
        cc.ChipConfig(_write_chip(tmp_path / "a", die=None)).die_bbox_px()
    assert cc.ChipConfig(_write_chip(tmp_path / "b", die="whole_image")).die_bbox_px() == (0.0, 0.0, 200.0, 100.0)
    assert cc.ChipConfig(_write_chip(tmp_path / "c", die="x: [10, 190]\n  y: [5, 95]")).die_bbox_px() == (
        10.0, 5.0, 190.0, 95.0)
    root = _write_chip(tmp_path / "d", die=None)
    with (root / "config" / "scale.yaml").open("a") as f:
        f.write("die_px: everything\n")
    with pytest.raises(ValueError, match="die_px"):
        cc.ChipConfig(root).die_bbox_px()


# --- picture size, huge pictures, pixel limit -------------------------------------------------------------------
def test_picture_size_must_equal_image_px(tmp_path: Path) -> None:
    tiles = _mod("tiles")
    pic = _picture(tmp_path / "pic.png", 210, 100)
    cfg = _mod("chipcfg").ChipConfig(_write_chip(tmp_path / "chip", picture=pic))
    with pytest.raises(ValueError, match=r"210 x 100.*200 x 100"):
        tiles.crop(0, 0, 10, 10, cfg=cfg)


def test_tiles_manifest_size_must_equal_image_px(tmp_path: Path) -> None:
    tiles = _mod("tiles")
    pic = _picture(tmp_path / "pic.png", 200, 90)
    tiles.make_tiles(pic, tmp_path / "tiles", tile=64)
    cfg = _mod("chipcfg").ChipConfig(_write_chip(tmp_path / "chip", tiles=tmp_path / "tiles"))
    with pytest.raises(ValueError, match=r"200 x 90.*200 x 100"):
        tiles.crop(0, 0, 10, 10, cfg=cfg)


def test_huge_picture_without_tiles_raises(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    tiles = _mod("tiles")
    pic = _picture(tmp_path / "pic.png", 200, 100)
    cfg = _mod("chipcfg").ChipConfig(_write_chip(tmp_path / "chip", picture=pic))
    monkeypatch.setattr(tiles, "HUGE_PX", 10_000)
    with pytest.raises(ValueError, match="tiles"):
        tiles.crop(0, 0, 10, 10, cfg=cfg)


def test_pixel_limit_scoped() -> None:
    tiles = _mod("tiles")
    assert Image.MAX_IMAGE_PIXELS is not None
    with tiles.no_pixel_limit():
        assert Image.MAX_IMAGE_PIXELS is None
    assert Image.MAX_IMAGE_PIXELS is not None


def test_make_tiles_restores_pixel_limit(tmp_path: Path) -> None:
    tiles = _mod("tiles")
    before = Image.MAX_IMAGE_PIXELS
    tiles.make_tiles(_picture(tmp_path / "p.png", 100, 70), tmp_path / "t", tile=64)
    assert Image.MAX_IMAGE_PIXELS == before


# --- deskew copy agrees with the Frame rotation ------------------------------------------------------------------
def test_deskew_matches_frame_rotation(tmp_path: Path) -> None:
    tiles = _mod("tiles")
    w, h, deg = 160, 100, 25.0
    a = np.zeros((h, w, 3), np.uint8)
    a[19:22, 119:122] = 255  # 3x3 dot centred on image px (120.5, 20.5) (pixel i spans [i, i + 1])
    src = tmp_path / "raw.png"
    Image.fromarray(a).save(src)
    out = tiles.deskew(src, tmp_path / "deskewed.png", deg, fill=(0, 0, 0))
    b = np.asarray(Image.open(out).convert("L"), float)
    assert b.shape == (h, w)
    yy, xx = np.mgrid[0:h, 0:w]
    m = b * (b > 20)
    cx, cy = (m * (xx + 0.5)).sum() / m.sum(), (m * (yy + 0.5)).sum() / m.sum()
    xu, yu = _mod("chipcfg").Frame(1.0, w, h, rotation_deg=deg).px_to_um(120.5, 20.5)
    assert abs(cx - xu) < 0.1 and abs(cy - (h - yu)) < 0.1, (cx, cy, xu, h - yu)


# --- render with a rotated frame ---------------------------------------------------------------------------------
def _mask_stats(m: np.ndarray) -> tuple[float, float, float]:
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
    wsum = m.sum()
    cx, cy = (m * (xx + 0.5)).sum() / wsum, (m * (yy + 0.5)).sum() / wsum
    dx, dy = xx + 0.5 - cx, yy + 0.5 - cy
    cxx, cyy, cxy = (m * dx * dx).sum(), (m * dy * dy).sum(), (m * dx * dy).sum()
    return float(cx), float(cy), float(0.5 * math.degrees(math.atan2(2 * cxy, cxx - cyy)))


def test_render_rotated_frame_places_rect(tmp_path: Path) -> None:
    cc, render = _mod("chipcfg"), _mod("render")
    root = _write_chip(tmp_path / "chip", rotation=30.0)
    cfg = cc.use(root)
    fr = cfg.frame
    c = np.asarray(fr.px_to_um(140.0, 35.0))
    rect = c + np.array([(-12, -2), (12, -2), (12, 2), (-12, 2)], float)  # 24 x 4 um along layout x
    gds = _gds_rect(tmp_path / "r.gds", rect)
    m = render.class_masks(gds, (0, 0, 200, 100), 1.0)["WG"]
    cx, cy, ang = _mask_stats(m)
    assert abs(cx - 140.0) < 0.3 and abs(cy - 35.0) < 0.3, (cx, cy)
    p0, p1 = fr.um_to_px(*c), fr.um_to_px(c[0] + 1, c[1])
    exp = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))  # layout +x as seen in raw px (y down)
    assert abs(ang - exp) < 1.0, (ang, exp)
    assert abs(m.sum() - 24 * 4) < 1.0
    # a window offset and zoomed: the same point at the expected output px
    m2 = render.class_masks(gds, (100, 10, 180, 60), 2.0)["WG"]
    cx2, cy2, _ = _mask_stats(m2)
    assert abs(cx2 - (140 - 100) * 2) < 0.5 and abs(cy2 - (35 - 10) * 2) < 0.5, (cx2, cy2)


def test_render_rotation_zero_exact_pixels(tmp_path: Path) -> None:
    cc, render = _mod("chipcfg"), _mod("render")
    cfg = cc.use(_write_chip(tmp_path / "chip"))
    rect = cfg.frame.pts_px_to_um([(40, 20), (60, 20), (60, 30), (40, 30)])
    m = render.class_masks(_gds_rect(tmp_path / "r.gds", rect), (0, 0, 200, 100), 1.0)["WG"]
    exp = np.zeros((100, 200), np.float32)
    exp[20:30, 40:60] = 1.0
    assert np.array_equal(m, exp)


# --- render --picture -----------------------------------------------------------------------------------------------
def test_micrograph_alternate_picture(tmp_path: Path) -> None:
    cc, render = _mod("chipcfg"), _mod("render")
    pic = _picture(tmp_path / "pic.png", 200, 100, 10)
    alt = _picture(tmp_path / "alt.png", 200, 100, 200)
    cc.use(_write_chip(tmp_path / "chip", picture=pic))
    assert np.asarray(render.micrograph((0, 0, 20, 10), 1.0))[0, 0, 0] == 10
    assert np.asarray(render.micrograph((0, 0, 20, 10), 1.0, picture=alt))[0, 0, 0] == 200
    bad = _picture(tmp_path / "bad.png", 199, 100)
    with pytest.raises(ValueError, match=r"199 x 100"):
        render.micrograph((0, 0, 20, 10), 1.0, picture=bad)
    gds = _gds_rect(tmp_path / "r.gds", np.array([(1, 1), (5, 1), (5, 5), (1, 5)], float))
    out = render.roi_figure(gds, (0, 0, 20, 10), 1.0, tmp_path / "roi.png", picture=alt)
    assert out.exists()


# --- enhancement ----------------------------------------------------------------------------------------------------
def test_enhance_stretch_maps_percentiles(tmp_path: Path) -> None:
    pytest.importorskip("skimage")
    enh = _mod("enhance")
    rng = np.random.default_rng(3)
    img = (rng.uniform(0.2, 0.7, (40, 60, 3)) * 255).astype(np.uint8)
    a = img / 255.0
    out = enh.enhance(img, gamma=1.0, amount=0.0)
    assert out.shape == img.shape and out.min() >= 0 and out.max() <= 1
    for c in range(3):
        lo, hi = np.percentile(a[..., c], [2, 99])
        assert np.allclose(out[..., c], np.clip((a[..., c] - lo) / (hi - lo), 0, 1), atol=1e-12)
    full = enh.enhance(img, clahe=True)
    assert full.shape == img.shape
    reg = enh.enhance(img, region=(10, 5, 30, 25), gamma=1.0, amount=0.0)
    lo, hi = np.percentile(a[5:25, 10:30, 0], [2, 99])
    assert np.allclose(reg[..., 0], np.clip((a[..., 0] - lo) / (hi - lo), 0, 1), atol=1e-12)


def test_enhance_cli_full_copy_usable_as_picture(tmp_path: Path) -> None:
    pytest.importorskip("skimage")
    enh, render, cc = _mod("enhance"), _mod("render"), _mod("chipcfg")
    rng = np.random.default_rng(4)
    pic = tmp_path / "pic.png"
    Image.fromarray((rng.uniform(0.3, 0.6, (100, 200, 3)) * 255).astype(np.uint8)).save(pic)
    root = _write_chip(tmp_path / "chip", picture=pic)
    out = tmp_path / "enh.png"
    enh.main(["--chip", str(root), "--out", str(out)])
    assert Image.open(out).size == (200, 100)
    cc.use(root)
    assert render.micrograph((0, 0, 200, 100), 1.0, picture=out).size == (200, 100)
    crop = tmp_path / "crop.png"
    enh.main(["--chip", str(root), "--out", str(crop), "--bbox", "10", "10", "30", "20", "--scale", "3"])
    assert Image.open(crop).size == (60, 30)


# --- PDF vector scale bar --------------------------------------------------------------------------------------------
def _pdf(tmp_path: Path, rotate: int) -> tuple[Path, Any]:
    pymupdf = pytest.importorskip("pymupdf")
    a = np.full((50, 100, 3), 255, np.uint8)
    a[10, 70] = (255, 0, 0)  # marker on image px (70.5, 10.5)
    png = tmp_path / "img.png"
    Image.fromarray(a).save(png)
    doc = pymupdf.open()
    page = doc.new_page(width=400, height=400)
    rect = pymupdf.Rect(50, 50, 250, 150) if rotate in (0, 180) else pymupdf.Rect(50, 50, 150, 250)
    page.insert_image(rect, filename=str(png), rotate=rotate)
    if rotate in (0, 180):
        page.draw_line((100, 140), (160, 140), width=1.0, color=(0, 0, 0))  # 60 pt = 30 image px
        page.insert_text((105, 135), "200 um", fontsize=6)
    else:
        page.draw_line((140, 100), (140, 160), width=1.0, color=(0, 0, 0))
        page.insert_text((120, 95), "200 um", fontsize=6)
    out = tmp_path / f"fig_{rotate}.pdf"
    doc.save(out)
    return out, pymupdf


@pytest.mark.parametrize("rotate", [0, 90])
def test_pdfscale_line_in_image_px(tmp_path: Path, rotate: int) -> None:
    pdfscale = _mod("pdfscale")
    pdf, pymupdf = _pdf(tmp_path, rotate)
    res = pdfscale.scale_lines(pdf, 1, image_index=1)
    assert res["image"]["width"] == 100 and res["image"]["height"] == 50
    assert abs(res["image"]["pt_per_px"] - 2.0) < 1e-6
    lines = [x for x in res["items"] if abs(x["len_pt"] - 60) < 0.5]
    assert len(lines) == 1, res["items"]
    assert abs(lines[0]["len_px"] - 30.0) < 1e-6
    assert any("200 um" in t["text"] for t in lines[0]["text_near"])
    # the placement transform: the red marker found on a page render maps back to its image px
    doc = pymupdf.open(pdf)
    pm = doc[0].get_pixmap(matrix=pymupdf.Matrix(4, 4))
    px = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[..., :3].astype(int)
    red = (px[..., 0] > 200) & (px[..., 1] < 80) & (px[..., 2] < 80)
    ys, xs = np.nonzero(red)
    assert len(xs)
    u, v = pdfscale.page_to_image(res["image"]["transform"], 100, 50, (xs.mean() + 0.5) / 4, (ys.mean() + 0.5) / 4)
    assert abs(u - 70.5) < 0.6 and abs(v - 10.5) < 0.6, (u, v)


# --- fitted layout preview --------------------------------------------------------------------------------------------
@pytest.mark.parametrize("extra, size", [([], (200, 72)), (["--square"], (200, 200))])
def test_render_preview_fit(tmp_path: Path, extra: list[str], size: tuple[int, int]) -> None:
    pytest.importorskip("klayout.lay")
    rp = importlib.import_module("pic_layouts.render_preview")
    gds = _gds_rect(tmp_path / "r.gds", np.array([(0, 0), (300, 0), (300, 100), (0, 100)], float))
    lyp = tmp_path / "x.lyp"
    lyp.write_text('<?xml version="1.0" encoding="utf-8"?>\n<layer-properties>\n</layer-properties>\n')
    out = tmp_path / "p.png"
    rp.main([str(gds), str(lyp), str(out), "200", *extra])
    assert Image.open(out).size == size  # fit: 200 x round(200 * (100 + 12) / (300 + 12))
