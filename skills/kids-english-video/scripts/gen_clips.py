#!/usr/bin/env python3
"""阶段 5：逐镜生成视频片段（分镜图作首帧）。

用法:
    python3 gen_clips.py --brief shots.json --out <项目>/clips
    python3 gen_clips.py --brief shots.json --out ... --only shot07,shot19 --force
    python3 gen_clips.py --brief shots.json --out ... --group 1/3   # 分组并行用
    python3 gen_clips.py --brief shots.json --out ... --strict-motion  # motion 含 CJK 直接报错

生成很慢（单段 2–10 分钟），务必放后台跑。脚本会跳过已存在的产物，失败可单段重跑。
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api  # noqa: E402

GUARD = ("EXACTLY ONE character in the entire frame. No second copy of the character, no other "
         "animals, no humans.")

# motion 里出现这些文字，生视频模型会把整句**当字幕烧进画面**（见 pitfalls.md #39）：
# 中文、日文假名、韩文。英文 motion 从未出现过烧录。
CJK_RE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uac00-\ud7af]")


def cjk_motions(shots: list[dict]) -> list[tuple[str, str]]:
    """挑出 motion 含 CJK 的镜次 → [(shot_id, motion)]。"""
    return [(s["id"], str(s.get("motion", "")))
            for s in shots if CJK_RE.search(str(s.get("motion", "")))]


def warn_cjk_motions(shots: list[dict], strict: bool) -> int:
    """motion 语言前置校验。返回 0 = 可以继续；非 0 = 该退出。

    缺省只**警告**并列出镜号（老页面的中文 motion 仍能重跑），
    `--strict-motion` 时直接拦下来（新页面建议开着跑）。
    """
    bad = cjk_motions(shots)
    if not bad:
        return 0
    head = "错误" if strict else "警告"
    print(f"{head}：{len(bad)}/{len(shots)} 个镜次的 motion 含中文/日文/韩文 —— "
          f"生视频模型会把整句当字幕烧进画面（pitfalls.md #39）。", flush=True)
    for sid, m in bad[:20]:
        print(f"  [{sid}] {m[:70]}", flush=True)
    if len(bad) > 20:
        print(f"  ...还有 {len(bad) - 20} 个", flush=True)
    if strict:
        print("已按 --strict-motion 中止：先把 motion 改成英文再跑。", flush=True)
        return 2
    print("仍继续生成。改英文 motion 更稳；要直接拦下来请加 --strict-motion。", flush=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--storyboard", default="", help="缺省取 <out>/../storyboard")
    ap.add_argument("--only", default="")
    ap.add_argument("--group", default="", help="分组，如 1/3 表示取第 1 组（共 3 组）")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--tier", default="standard")
    ap.add_argument("--strict-motion", action="store_true",
                    help="motion 含 CJK 时直接报错退出（缺省只警告）")
    args = ap.parse_args()

    brief = api.load_brief(args.brief)
    style = brief.get("style", "")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    sb = Path(args.storyboard) if args.storyboard else out.parent / "storyboard"

    shots = brief["shots"]
    if args.group:
        i, n = (int(x) for x in args.group.split("/"))
        shots = [s for k, s in enumerate(shots) if k % n == i - 1]
    only = {s.strip() for s in args.only.split(",") if s.strip()}
    if only:
        shots = [s for s in shots if s["id"] in only]

    if warn_cjk_motions(shots, args.strict_motion):
        return 2

    for shot in shots:
        sid = shot["id"]
        target = out / f"{sid}.mp4"
        if target.is_file() and target.stat().st_size > 100_000 and not args.force:
            print(f"跳过 {sid}")
            continue
        first = sb / f"{sid}.png"
        if not first.is_file():
            print(f"[{sid}] 缺少首帧图 {first}，跳过")
            continue
        dur = float(shot.get("duration", 3.0))
        req = max(3, math.ceil(dur))
        guard = f"{GUARD} " if shot.get("guard", True) else ""
        prompt = f"{style} {guard}Action: {shot['motion']}"
        print(f"[{sid}] 生成中（目标 {dur}s / 请求 {req}s）...", flush=True)
        if api.generate_video(prompt, target, duration=float(req), tier=args.tier,
                              first_frame=first):
            print(f"[{sid}] 已保存", flush=True)

    print("DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())