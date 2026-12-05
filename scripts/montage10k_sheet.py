"""Contact sheets for the 10k-components montage (DevLog-022): one 4x4 sheet per type, in video order, from the same
assembly the renderer uses. Each tile: the crop (contain-fit), slot number, pick file:n, source id, credit.

    cd scripts && uv run --with pillow python montage10k_sheet.py

Writes cache/showcase_video/montage10k/sheets/NN_<type>.png.
"""

from __future__ import annotations

import montage10k_pool as pool_mod
import montage10k_render as rend
from PIL import Image, ImageDraw, ImageFont

TILE, CAP, COLS = 420, 46, 4
OUT = rend.BASE / "sheets"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    slots = rend.assemble()
    f = ImageFont.truetype(rend.FONT, 15)
    fh = ImageFont.truetype(rend.FONT, 26)
    for ti, (key, label, _) in enumerate(pool_mod.TYPES36_SPEC):
        rows = slots[key]
        sheet = Image.new("RGB", (COLS * TILE, 40 + 4 * (TILE + CAP)), (20, 20, 20))
        dr = ImageDraw.Draw(sheet)
        dr.text((8, 6), f"{ti + 1:02d} {label}  ({len(rows)}/16)", font=fh, fill=(255, 255, 255))
        for i in range(16):
            x, y = (i % COLS) * TILE, 40 + (i // COLS) * (TILE + CAP)
            dr.rectangle([x + 2, y + 2, x + TILE - 3, y + TILE - 3], fill=(0, 0, 0))
            if i >= len(rows):
                dr.text((x + 8, y + 8), f"{i + 1}: EMPTY", font=f, fill=(255, 80, 80))
                continue
            r = rows[i]
            im = Image.open(r["file"]).convert("RGB")
            s = min((TILE - 8) / im.width, (TILE - 8) / im.height)
            im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
            sheet.paste(im, (x + (TILE - im.width) // 2, y + (TILE - im.height) // 2))
            dr.text((x + 6, y + TILE + 2), f"{i + 1}. {r['cls']}:{r['n']}  {r['source_id']}", font=f, fill=(255, 220, 120))
            dr.text((x + 6, y + TILE + 22), rend.credit(r)[:58], font=f, fill=(200, 200, 200))
        out = OUT / f"{ti + 1:02d}_{key}.png"
        sheet.save(out)
        print(out.name, len(rows))


if __name__ == "__main__":
    main()
