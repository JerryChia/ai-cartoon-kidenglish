#!/usr/bin/env python3
"""字幕图宽度自查：有没有英文行被画布切掉（贴到左右边缘）。

字幕是单行固定字号居中渲染的，句子一长就超宽被裁 —— 只看"有没有字幕"看不出来，
必须量**墨迹边界**：alpha > 30 的最左/最右列触到 x=0 或 x=w-1 就是被切。
渲染侧的超宽缩字号策略在 `subtitle_style.fit_en_size()`（见 references/pitfalls.md 第 33 条）。

字幕图是产物，在 tmp 根下：`<分类>/tmp/pageNNN/subs/`（见 `_paths.py`）。

用法:
    python3 check_subs_fit.py --root <分类>/work [--tmp <tmp 根>] [--report <md 路径>] [--margin 0.005]

退出码：0 = 没有切边；1 = 有切边（可挂到 CI / 交付前自查）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _paths  # noqa: E402
import subtitle_style as st  # noqa: E402


def ink_cols(png: Path) -> tuple[int, int, int] | None:
    a = np.array(Image.open(png).convert("RGBA"))[:, :, 3]
    if a.max() == 0:
        return None                      # 该镜无字幕
    cols = np.where(a.max(axis=0) > 30)[0]
    return int(cols.min()), int(cols.max()), int(a.shape[1])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="work 根目录")
    _paths.add_tmp_arg(ap)
    ap.add_argument("--report", default="", help="可选：写一份 markdown 清单")
    ap.add_argument("--margin", type=float, default=0.005,
                    help="两侧至少留出的边距（占画面宽比例，默认 0.5%%）")
    args = ap.parse_args()

    root = Path(args.root)
    tmp = _paths.tmp_root(root, args.tmp)
    clipped: list[tuple[str, str, int, int, int]] = []
    tight: list[tuple[str, str, int, int, int]] = []
    total = 0
    for page in sorted(root.glob("page[0-9][0-9][0-9]")):
        subs = tmp / page.name / "subs"
        if not subs.is_dir():
            continue
        for png in sorted(subs.glob("shot*.png")):
            got = ink_cols(png)
            if got is None:
                continue
            total += 1
            lo, hi, w = got
            need = max(1, round(w * args.margin))
            if lo <= 0 or hi >= w - 1:
                clipped.append((page.name, png.stem, lo, hi, w))
            elif lo < need or (w - 1 - hi) < need:
                tight.append((page.name, png.stem, lo, hi, w))

    def rows(items):
        return [f"| {p} | {s} | {lo} | {hi} | {w} |" for p, s, lo, hi, w in items]

    print(f"扫描 {total} 张有字的字幕图：被切 {len(clipped)} 张，贴边（边距 < {args.margin:.1%}）{len(tight)} 张")
    for p, s, lo, hi, w in clipped:
        print(f"  ✗ {p} {s}  墨迹 x={lo}..{hi} / 画面宽 {w}  ← 被切")
    for p, s, lo, hi, w in tight:
        print(f"  · {p} {s}  墨迹 x={lo}..{hi} / 画面宽 {w}  （贴边）")

    if args.report:
        out = Path(args.report)
        out.parent.mkdir(parents=True, exist_ok=True)
        md = ["# 字幕图宽度自查", "",
              f"扫描 {total} 张有字的字幕图：被切 **{len(clipped)}** 张，贴边 **{len(tight)}** 张。",
              f"判定口径：alpha>30 的墨迹列触到 x=0 或 x=w-1 即被切；两侧边距 < {args.margin:.1%} 记为贴边。",
              "缩字号策略见 `subtitle_style.fit_en_size()`（`references/pitfalls.md` 第 33 条）。", ""]
        if clipped:
            md += ["## 被切", "", "| 页 | 镜 | 墨迹左 | 墨迹右 | 画面宽 |", "|---|---|---|---|---|", *rows(clipped), ""]
        if tight:
            md += ["## 贴边", "", "| 页 | 镜 | 墨迹左 | 墨迹右 | 画面宽 |", "|---|---|---|---|---|", *rows(tight), ""]
        out.write_text("\n".join(md) + "\n", encoding="utf-8")
        print(f"清单已写入 {out}")

    return 1 if clipped else 0


if __name__ == "__main__":
    raise SystemExit(main())