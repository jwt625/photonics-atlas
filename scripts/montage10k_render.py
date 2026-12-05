"""Render the 10k-components montage (DevLog-022): 36 types x 16 flashes on the sixteenth-note grid of the looped
soundtrack, 1080x1080, slow zoom per type, type name top centre, source credit at the bottom. Missing crops = black.

    uv run --with pillow python scripts/montage10k_render.py --audio <loop1x.wav> --out <mp4> [--fps 30] [--scale 1]

Assembly (which crop fills which slot) is written next to the output as <out>.assembly.json.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

import montage10k_pool as pool_mod
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "cache/showcase_video/montage10k"
S16 = 60 / 106 / 4  # sixteenth note, s
PER_TYPE = 16
ZOOM_END = 1.12  # zoom factor reached at the end of each bar
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"

# Wave-1 family picks split across several types: keyword rules on "what" + "fig" (first match wins).
SPLIT_RULES: dict[str, list[tuple[str, str]]] = {
    "fiber_coupler": [(r"grating", "grating_coupler"), (r".", "edge_coupler")],
    "splitter": [(r"\bmmi\b|multimode interference", "mmi"), (r".", "dc")],
    "resonator": [(r"disk|wedge|toroid", "disk"), (r"photonic[- ]crystal|\bphc\b|nanobeam|L3", "phc"), (r".", "ring")],
    "wdm": [(r"awg|arrayed|echelle|concave|planar.*grating", "awg"), (r"\bring", "ring_filter"), (r".", "mzi_filter")],
    "mode_pol": [(r"polari|\bpsr\b|\bpbs\b|rotator", "pol"), (r".", "mode")],
    "phase_shifter": [(r"heater|thermo|thermal", "to_ps"), (r".", "other_ps")],
    "modulator": [(r"ring|disk|cavity|resonat", "ring_mod"), (r"\beam\b|electro-?absorption|phase modulator", "phase_mod"),
                  (r".", "mzm")],
    "photodetector": [(r"germanium|\bge\b|ge-on|ge pd", "ge_pd"),
                      (r"graphene|snspd|superconduct|avalanche|\bapd\b|vertical", "other_pd"), (r".", "iii_v_pd")],
    "laser": [(r"comb|soliton|kerr", "comb"), (r"\bdfb\b", "dfb"),
              (r"tunable|vernier|self-injection|\bsil\b|external[- ]cavity", "tunable"),
              (r"heterogeneous|bonded|hybrid|on si|on sin|iii-v", "het_laser"), (r".", "laser_diode")],
}
# wave-1 picks the keyword rules misplace and no type should show (cls, n): splitter 13 shang2015 is a star coupler
# fiber_coupler 2 dana2024 is a photonic lantern (shown under mode converters via mode_pol 3, not as an edge coupler)
# splitter 12 han2015 is the same panel as switch 4
EXCLUDE = {("splitter", 13), ("fiber_coupler", 2), ("splitter", 12)}
ONE_TO_ONE = {"crossing": "crossing", "chip_coupler": "chip_coupler", "switch": "switch", "amplifier": "amplifier",
              "freq_converter": "freq_conv", "emitter": "emitter", "isolator": "isolator", "reflector": "reflector"}


def read_picks(cls: str) -> list[dict]:
    p = BASE / "picks" / f"{cls}.jsonl"
    if not p.exists():
        return []
    rows = [json.loads(ln) for ln in open(p) if ln.strip()]
    out = []
    for r in rows:
        f = BASE / "crops" / cls / f"{r['n']:02d}.png"
        if not r.get("spare") and f.exists() and (cls, r["n"]) not in EXCLUDE:
            out.append({**r, "file": str(f)})
    return out


def assemble() -> dict[str, list[dict]]:
    slots: dict[str, list[dict]] = {k: [] for k, _, _ in pool_mod.TYPES36_SPEC}
    for fam, t in ONE_TO_ONE.items():
        slots[t] += read_picks(fam)
    cpath = BASE / "credits.json"
    credits = {k: v for k, v in json.loads(cpath.read_text()).items() if not k.startswith("_")} if cpath.exists() else {}
    for t, fams in credits.items():
        for fam, ns in fams.items():
            slots[t] += [r for r in read_picks(fam) if r["n"] in ns]
    credited = {(fam, n) for fams in credits.values() for fam, ns in fams.items() for n in ns}
    for fam, rules in SPLIT_RULES.items():
        for r in read_picks(fam):
            if (fam, r["n"]) in credited:
                continue
            text = f"{r.get('what', '')} {r.get('fig', '')}"
            for pat, t in rules:
                if re.search(pat, text, re.I):
                    if t not in credits:  # a type with reported credits takes only those
                        slots[t].append(r)
                    break
    for k in slots:
        slots[k] += read_picks(f"t_{k}")
        if k == "reflector":
            slots[k] += read_picks("t_reflector_b")
        seen, uniq = set(), []
        for r in slots[k]:
            if r["source_id"] not in seen:
                seen.add(r["source_id"])
                uniq.append(r)
        slots[k] = uniq[:PER_TYPE]
    return slots


def _first_authors() -> dict[str, str]:
    """source_id -> first author: pool files, then affiliation observations (a1)."""
    out: dict[str, str] = {}
    for f in (BASE / "pool36").glob("*.jsonl"):
        for ln in open(f):
            r = json.loads(ln)
            if r.get("first_author"):
                out.setdefault(r["source_id"], r["first_author"])
    for sid, name in pool_mod.first_authors().items():
        out.setdefault(sid, name)
    return out


FIRST = _first_authors()


# Surnames checked against each paper's page-1 author line (text.md). Overrides cover paper-id fallbacks, compound
# surnames without a particle, and picks whose first_author field is wrong (garciablanco2025: first author is
# Osornio-Martinez; Garcia-Blanco is last author). alexander2024 (Nature 2025) is bylined "PsiQuantum team".
SURNAME_FIX = {"lit:delhaye2008": "Del\u2019Haye", "lit:sherwooddroz2011": "Sherwood-Droz", "lit:acoleyen2010": "Van Acoleyen",
               "lit:kiani2023": "Miarabbas Kiani", "lit:zaoui2014": "Sfar Zaoui", "lit:lahijani2026": "Vosoughi Lahijani",
               "lit:hosseini2009": "Shah Hosseini", "lit:hosseini2010": "Shah Hosseini",
               "lit:garciablanco2025": "Osornio-Martinez", "lit:ruiz2021": "Pita Ruiz", "eo:sayem2026b": "Al Sayem"}
AUTHOR_TEXT = {"lit:alexander2024": "PsiQuantum team"}  # credit reads "<text>, <venue> <year>" (no "et al.")
PARTICLES = {"van", "von", "de", "del", "der", "den", "da", "di", "du", "le", "la", "dos", "des", "ten", "ter"}


def _case(tok: str) -> str:
    """ALL-CAPS or all-lowercase name token -> capitalized per hyphen / apostrophe segment."""
    if not (tok.isupper() or tok.islower()):
        return tok
    return re.sub(r"[^\W\d_]+", lambda m: m.group(0).capitalize(), tok.lower())


def surname(r: dict) -> str:
    if r["source_id"] in SURNAME_FIX:
        return SURNAME_FIX[r["source_id"]]
    name = (r.get("first_author") or FIRST.get(r["source_id"], "")).strip()
    if name:
        toks = name.replace(",", " ").split()
        i = len(toks) - 1
        while i > 0 and toks[i - 1].lower() in PARTICLES:  # keep "van", "De", ... with the surname
            i -= 1
        parts = toks[i:]
        # particles keep the paper's own case ("van Rees", "Van Gasse"); all-caps names get "Van"
        return " ".join(_case(t) if not (t.lower() in PARTICLES and not t.isupper()) else t for t in parts)
    return _case(re.sub(r"\d.*$", "", r["source_id"].split(":", 1)[1]))  # paper id is <firstauthor><year>[a-z]


# venue spellings unified; (venue, year) where the pick metadata is missing or wrong, taken from the paper's DOI:
# 10.1364/cleo_at.2024.am4j.4 is CLEO 2024; 10.1109/group4.2012.6324140 is IEEE Group IV Photonics 2012
VENUE_FIX = {"IEEE photonics journal": "IEEE Photonics Journal", "Light Science & Applications":
             "Light: Science & Applications", "Laser & Photonics Review": "Laser & Photonics Reviews",
             "arXiv preprint": "arXiv",
             "Technical digest - International Electron Devices Meeting/Technical digest": "IEDM"}
CREDIT_FIX = {"eo:qi2024": ("CLEO", "2024"), "lit:keyvaninia2012": ("IEEE Group IV Photonics", "2012"),
              "lit:sun2026a": ("Light: Science & Applications", "2026")}  # DOI 10.1038/s41377-026-02490-4
# Journal year where the pick carries the arXiv / received year (eo pool year = arXiv v1 year); checked against each
# paper's volume, DOI and page-1 dates (fresh-context audit 2026-12-04). IEEE papers keep their online year.
YEAR_FIX = {"eo:ummethala2021": "2021", "eo:yue2025": "2025", "eo:valdez2023": "2023", "eo:cai2025": "2026",
            "eo:valdez2023a": "2023", "eo:zhong2026": "2026", "eo:wang2018": "2018", "eo:tan2024": "2024",
            "eo:shen2021": "2022", "eo:hsu2024": "2024", "eo:witmer2020": "2020", "eo:giambra2021": "2021",
            "eo:heidari2022": "2022", "eo:datta2020": "2020", "eo:taki2024": "2024", "eo:churaev2023": "2023",
            "eo:renaud2023": "2023", "eo:he2019": "2019", "lit:grottke2020": "2021", "lit:ruiz2021": "2022"}


def credit(r: dict) -> str:
    sn = surname(r)
    venue = re.sub(r"\s*\(.*?\)", "", r.get("venue", "") or "").split(",")[0].strip()
    year = r.get("year", "")
    if r["source_id"] in CREDIT_FIX:
        venue, year = CREDIT_FIX[r["source_id"]]
    year = YEAR_FIX.get(r["source_id"], year)
    venue = re.sub(r"\s+\d+$", "", venue)  # trailing journal volume ("Optics Express 30")
    if year and re.search(rf"\b{year}\b", venue):  # e.g. "CLEO 2023", "2018 IEEE ... Systems"
        venue = re.sub(rf"\s*\b{year}\b\s*", " ", venue).strip()
    venue = VENUE_FIX.get(venue, venue)
    head = f"{AUTHOR_TEXT[r['source_id']]}, " if r["source_id"] in AUTHOR_TEXT else (f"{sn} et al., " if sn else "")
    return f"{head}{venue} {year}".strip()


def fit_font(s: str, size: int, max_w: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(FONT, size)
    while f.getlength(s) > max_w and size > 10:
        size -= 1
        f = ImageFont.truetype(FONT, size)
    return f


def text_stroke(draw: ImageDraw.ImageDraw, xy, s, font, anchor="la"):
    draw.text(xy, s, font=font, fill=(255, 255, 255), anchor=anchor, stroke_width=max(2, font.size // 14),
              stroke_fill=(0, 0, 0))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--scale", type=float, default=1.0, help="0.5 for a fast half-res preview")
    a = ap.parse_args()

    W = H = int(round(1080 * a.scale / 2) * 2)
    top, bot, side = int(96 * a.scale), int(84 * a.scale), int(36 * a.scale)
    box_w, box_h = W - 2 * side, H - top - bot
    f_credit = ImageFont.truetype(FONT, int(28 * a.scale))
    labels = {k: lab for k, lab, _ in pool_mod.TYPES36_SPEC}
    order = [k for k, _, _ in pool_mod.TYPES36_SPEC]

    slots = assemble()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    asm = {k: [{"slot": i + 1, "source_id": r["source_id"], "cls": r["cls"], "n": r["n"], "credit": credit(r),
                "what": r.get("what", "")} for i, r in enumerate(slots[k])] for k in order}
    Path(str(out) + ".assembly.json").write_text(json.dumps(asm, indent=1, ensure_ascii=False))
    filled = sum(len(v) for v in slots.values())
    print(f"slots filled {filled} / {len(order) * PER_TYPE}")

    # pre-fit each crop to the image box at the final zoom
    cache: dict[str, Image.Image | None] = {}

    def fitted(path: str) -> Image.Image | None:
        if path not in cache:
            try:  # lanes may renumber crops while a preview renders: a vanished crop shows black
                im = Image.open(path).convert("RGB")
            except FileNotFoundError:
                cache[path] = None
                return None
            s = min(box_w / im.width, box_h / im.height) * ZOOM_END
            cache[path] = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
        return cache[path]

    dur = 576 * S16
    tmp = out.with_suffix(".part.mp4")
    nframes = int(round(dur * a.fps))
    ff = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(a.fps),
         "-i", "-", "-i", a.audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(tmp)],
        stdin=subprocess.PIPE,
    )
    assert ff.stdin is not None
    for fi in range(nframes):
        t = fi / a.fps
        k = min(int(t / S16 + 1e-9), 575)
        ti, si = divmod(k, PER_TYPE)
        key = order[ti]
        u = (t - ti * PER_TYPE * S16) / (PER_TYPE * S16)
        z = 1 + (ZOOM_END - 1) * min(max(u, 0.0), 1.0)
        frame = Image.new("RGB", (W, H), (0, 0, 0))
        dr = ImageDraw.Draw(frame)
        big = fitted(slots[key][si]["file"]) if si < len(slots[key]) else None
        if big is not None:
            r = slots[key][si]
            s = z / ZOOM_END
            im = big.resize((max(1, round(big.width * s)), max(1, round(big.height * s))), Image.BILINEAR)
            # center in the box, clip to the box
            cx, cy = side + box_w / 2, top + box_h / 2
            x0, y0 = round(cx - im.width / 2), round(cy - im.height / 2)
            bx0, by0, bx1, by1 = side, top, side + box_w, top + box_h
            sx0, sy0 = max(bx0 - x0, 0), max(by0 - y0, 0)
            sx1, sy1 = min(bx1 - x0, im.width), min(by1 - y0, im.height)
            frame.paste(im.crop((sx0, sy0, sx1, sy1)), (x0 + sx0, y0 + sy0))
            c = credit(r)
            text_stroke(dr, (W // 2, H - bot // 2), c, fit_font(c, f_credit.size, W - 2 * side), anchor="mm")
        text_stroke(dr, (W // 2, top // 2), labels[key], fit_font(labels[key], f_credit.size, W - 2 * side), anchor="mm")
        ff.stdin.write(np.asarray(frame).tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    tmp.replace(out)
    print(out, nframes, "frames")


if __name__ == "__main__":
    main()
