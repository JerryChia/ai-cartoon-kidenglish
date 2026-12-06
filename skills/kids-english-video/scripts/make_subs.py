#!/usr/bin/env python3
"""阶段 6：渲染双语字幕透明 PNG（英文在上 / 中文在下，白粗体 + 黑描边）。

样式参数全部来自 `subtitle_style.py`，与软字幕版（ASS）共用，改样式只改那一处。

用法:
    python3 make_subs.py --brief <W>/brief.json --out <T>/subs [--width 1344 --height 768]
    （<W> = <分类>/work/pageNNN 入库件，<T> = <分类>/tmp/pageNNN 产物，见 _paths.py）

shots.json 中每镜可带 sub_en / sub_cn；两者皆空则输出全透明图（该镜无字幕）。
"""
from __future__ import annotations

import argparse
import json
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subtitle_style as st  # noqa: E402


@lru_cache(maxsize=None)
def _font(path: str, size: int, index: int = 0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.load_default()


def _size(draw, text, font):
    box = draw.textbbox((0, 0), text, font=font, stroke_width=0)
    return box[2] - box[0], box[3] - box[1]


def _en_font_at(text: str, size: int):
    """英文行的字体（按给定字号）——也是交给 subtitle_style 量宽的函数。"""
    return _font(st.FONT_EN, size, st.FONT_EN_INDEX)


def render(w: int, h: int, en: str | None, cn: str | None, tag: str = "") -> Image.Image:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if not en and not cn:
        return img
    draw = ImageDraw.Draw(img)
    f_cn = _font(st.FONT_CN, st.cn_size(w), st.FONT_CN_INDEX)
    rows = []
    if en:
        measure = lambda t, size: _size(draw, t, _en_font_at(t, size))[0]  # noqa: E731
        size = st.fit_en_size(en, w, measure)
        f_en = _en_font_at(en, size)
        ew, _eh = _size(draw, en, f_en)
        if ew > st.en_max_width(w):
            print(f"  ⚠ {tag or en[:20]} 英文行到缩字号下限仍超宽（{ew}px > {st.en_max_width(w)}px）")
        rows.append((en, f_en, ew, st.base_y(h), st.en_stroke(w)))
    if cn:
        cw, _ch = _size(draw, cn, f_cn)
        rows.append((cn, f_cn, cw, st.cn_y(h), st.cn_stroke(w)))
    for text, font, tw, y, stroke in rows:
        draw.text(((w - tw) // 2, y), text, font=font, fill=st.TEXT_RGBA,
                  stroke_width=stroke, stroke_fill=st.STROKE_RGBA)
    return img


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1344)
    ap.add_argument("--height", type=int, default=768)
    args = ap.parse_args()

    brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for shot in brief["shots"]:
        img = render(args.width, args.height, shot.get("sub_en"), shot.get("sub_cn"), shot["id"])
        img.save(out / f"{shot['id']}.png")
    print(f"已渲染 {len(brief['shots'])} 张字幕图 -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())