#!/usr/bin/env python3
"""列出「字幕跟着配音走」之后，各页字幕时间点的变化（只列真正变的句子）。

字幕口径（build_video.sub_windows）：字幕窗口 = 整镜窗口整体后移「顺延量」，
右端再伸到配音念完；若撞上下一句字幕，就在下一句字幕开头停住。
本脚本只报告变化，不写成片 —— 改完口径用 `build_video.py` 重合成。

用法：
    python3 report_subtitle_sync.py                 # 写 <分类>/work/_audit/subtitle_sync.md
    python3 report_subtitle_sync.py --print         # 只打印
"""
import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _paths  # noqa: E402
import build_video as bv  # noqa: E402


def scan(root: Path, tmp: Path) -> tuple[str, list[str], dict]:
    rows: list[str] = []
    tot_pages = tot_lines = tot_ext = 0
    summary: dict[str, list] = {}
    for proj in sorted(p for p in root.glob("page*") if (p / "brief.json").is_file()):
        prod = tmp / proj.name                 # 产物：clips / voice / subs 都在 tmp 根下
        if not (prod / "voice").is_dir():
            continue
        brief = json.loads((proj / "brief.json").read_text(encoding="utf-8"))
        shots = brief["shots"]
        try:
            L = bv.compute_lengths(shots, prod / "clips", prod / "voice")
            plan, _ = bv.voice_plan(shots, L, prod / "voice")
        except Exception as e:                      # 素材不全的页跳过
            print(f"{proj.name}: 跳过（{e}）", file=sys.stderr)
            continue
        win = bv.sub_windows(shots, L, plan) or {}
        starts, t = {}, 0.0
        for s in shots:
            starts[s["id"]] = t
            t += L[s["id"]]
        hit = []
        for p in plan:
            sid = p["shot"]
            a, b = win[sid]
            ss, se = starts[sid], starts[sid] + L[sid]
            if p["shift"] > 0.01 or abs(b - se) > 0.05:
                hit.append((sid, p["shift"], a, b, ss, se))
        if not hit:
            continue
        tot_pages += 1
        tot_lines += len(hit)
        tot_ext += sum(1 for _, _, _, b, _, se in hit if abs(b - se) > 0.05)
        summary[proj.name] = hit
        rows.append(f"\n### {proj.name}（{len(hit)} 句）")
        rows.append("| 镜 | 配音顺延 | 原字幕（整镜） | 新字幕（跟配音） | 变化 |")
        rows.append("|---|---|---|---|---|")
        for sid, sh, a, b, ss, se in hit:
            chg = []
            if sh > 0.01:
                chg.append(f"起 +{sh:.2f}s")
            if abs(b - se) > 0.05:
                chg.append(f"止 {b - se:+.2f}s")
            rows.append(f"| {sid} | {sh:.2f}s | {ss:.2f}–{se:.2f} | {a:.2f}–{b:.2f} | "
                        f"{'，'.join(chg)} |")
    head = (f"# 字幕跟随配音：时间点变化清单\n\n"
            f"共 {tot_pages} 页 / {tot_lines} 句字幕的时间点与「整镜铺字幕」不同"
            f"（顺延的句子整窗往后挪，配音越过镜尾继续念的句子右端伸到念完）。\n"
            f"没有顺延、配音也没越过镜尾的句子，字幕窗口与原来逐帧一致。\n"
            f"口径见 `build_video.py` 的 `sub_windows()`；由 `report_subtitle_sync.py` 生成。\n")
    return head + "\n".join(rows) + "\n", summary


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="", help="分类的 work 根目录（缺省读 $KIDS_VIDEO_PAGES_ROOT）")
    ap.add_argument("--out", default="", help="缺省写 <root>/_audit/subtitle_sync.md")
    ap.add_argument("--tmp", default="", help="产物根目录（缺省 <root>/../tmp）")
    ap.add_argument("--print", action="store_true", help="只打印，不写文件")
    args = ap.parse_args()

    root = args.root or os.environ.get("KIDS_VIDEO_PAGES_ROOT", "")
    if not root:
        raise SystemExit("请用 --root <分类>/work 或设置 KIDS_VIDEO_PAGES_ROOT")
    text, summary = scan(Path(root), _paths.tmp_root(root, args.tmp))
    if args.print:
        print(text)
        return 0
    out = Path(args.out) if args.out else Path(root) / "_audit" / "subtitle_sync.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    n_lines = sum(len(v) for v in summary.values())
    print(f"{len(summary)} 页 / {n_lines} 句字幕时间点有变化 → {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())