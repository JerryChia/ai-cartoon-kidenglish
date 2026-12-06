#!/usr/bin/env python3
"""逐段抽帧排查板：每段取 首/中/尾 三帧，拼成一张总览图。

必须逐段自查，重点看：冒出第二只角色、道具穿帮、屏幕方向跑反、动作糊团。

用法:
    python3 review_clips.py --clips <T>/clips --out <T>/review/all_clips.png   # <T> = tmp/pageNNN
"""
from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def probe_duration(path: Path) -> float:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True,
    )
    return float(res.stdout.strip())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=300)
    ap.add_argument("--frames", type=int, default=3)
    args = ap.parse_args()

    clips_dir = Path(args.clips)
    files = sorted(clips_dir.glob("shot*.mp4"))
    if not files:
        raise SystemExit(f"{clips_dir} 下没有 shot*.mp4")

    w = args.width
    h = round(w * 9 / 16)
    n = args.frames
    pad, lab = 6, 54

    with tempfile.TemporaryDirectory() as tmp:
        thumbs: list[list[Path]] = []
        for f in files:
            dur = probe_duration(f)
            ts = [0.15] + [dur * (k / (n - 1)) for k in range(1, n - 1)] + [max(0.1, dur - 0.25)] if n > 2 \
                else [0.15, max(0.1, dur - 0.25)]
            row = []
            for k, t in enumerate(ts[:n]):
                p = Path(tmp) / f"{f.stem}_{k}.png"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(f),
                                "-frames:v", "1", "-vf", f"scale={w}:{h}", str(p)],
                               capture_output=True)
                row.append(p)
            thumbs.append(row)

        sheet = Image.new("RGB", (lab + n * (w + pad) + pad, len(files) * (h + pad) + pad),
                          (250, 247, 242))
        d = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 22)
        except OSError:
            font = ImageFont.load_default()

        for r, row in enumerate(thumbs):
            d.text((8, pad + r * (h + pad) + h // 2 - 12), files[r].stem.replace("shot", ""),
                   font=font, fill=(200, 90, 40))
            for c, p in enumerate(row):
                if p.is_file():
                    sheet.paste(Image.open(p).convert("RGB"), (lab + c * (w + pad), pad + r * (h + pad)))

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    print(f"已保存 {out} ({sheet.width}x{sheet.height}) 共 {len(files)} 段")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())