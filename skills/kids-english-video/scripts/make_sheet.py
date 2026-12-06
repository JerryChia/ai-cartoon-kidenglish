#!/usr/bin/env python3
"""把分镜图拼成一张带标注的分镜板（给用户确认用）。

用法:
    python3 make_sheet.py --brief <W>/brief.json --storyboard <T>/storyboard \
        --out <T>/storyboard/sheet.png        # <W> = work/pageNNN，<T> = tmp/pageNNN
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_EN = "/System/Library/Fonts/HelveticaNeue.ttc"
FONT_CN = "/System/Library/Fonts/Supplemental/Songti.ttc"
BG, CARD, ACCENT, TEXT, MUTED = (250, 247, 242), (255, 255, 255), (232, 148, 62), (48, 44, 40), (120, 112, 104)


def _font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.load_default()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--storyboard", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--title", default="Storyboard")
    ap.add_argument("--subtitle", default="")
    args = ap.parse_args()

    brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    shots = brief["shots"]
    sb = Path(args.storyboard)

    tile_w, tile_h, pad, cap_h, head_h = 480, 270, 16, 92, 96
    cols = args.cols
    rows = (len(shots) + cols - 1) // cols
    cell_h = tile_h + cap_h + pad
    width = pad + cols * (tile_w + pad)
    height = head_h + pad + rows * cell_h

    sheet = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(sheet)
    f_title = _font(FONT_EN, 36)
    f_sub = _font(FONT_CN, 19)
    f_num = _font(FONT_EN, 24)
    f_time = _font(FONT_EN, 16)
    f_scene = _font(FONT_CN, 15)
    f_en = _font(FONT_EN, 15)
    f_cn = _font(FONT_CN, 15)

    d.text((pad, 22), args.title, font=f_title, fill=TEXT)
    if args.subtitle:
        d.text((pad, 66), args.subtitle, font=f_sub, fill=MUTED)
    d.line([(pad, head_h - 6), (width - pad, head_h - 6)], fill=(226, 218, 208), width=2)

    t = 0.0
    for idx, shot in enumerate(shots):
        r, c = divmod(idx, cols)
        x = pad + c * (tile_w + pad)
        y = head_h + pad + r * cell_h
        d.rounded_rectangle([x, y, x + tile_w, y + tile_h + cap_h], radius=12, fill=CARD,
                            outline=(232, 226, 218), width=1)

        img_path = sb / f"{shot['id']}.png"
        if img_path.is_file():
            sheet.paste(Image.open(img_path).convert("RGB").resize((tile_w, tile_h), Image.LANCZOS), (x, y))
        else:
            d.text((x + 12, y + 12), f"missing {shot['id']}", font=f_en, fill=(200, 80, 80))

        num = shot["id"].replace("shot", "")
        d.rounded_rectangle([x + 10, y + 10, x + 60, y + 42], radius=8, fill=ACCENT)
        d.text((x + 20, y + 16), num, font=f_num, fill=(255, 255, 255))

        cy = y + tile_h + 8
        d.text((x + 12, cy), f"{t:.1f}-{t + float(shot['duration']):.1f}", font=f_time, fill=ACCENT)
        d.text((x + 100, cy), shot.get("label", ""), font=f_scene, fill=MUTED)
        cy += 22
        d.text((x + 12, cy), shot.get("sub_en") or "（无字幕）", font=f_en, fill=TEXT)
        cy += 21
        d.text((x + 12, cy), shot.get("sub_cn") or "——", font=f_cn, fill=MUTED)
        t += float(shot["duration"])

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=95)
    print(f"已保存 {out} ({sheet.width}x{sheet.height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())