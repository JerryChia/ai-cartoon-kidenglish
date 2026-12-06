#!/usr/bin/env python3
"""分步进度检查：扫描一个目录下的所有项目，打印 G1–G5 各阶段完成度。

用法:
    python3 status.py --root <分类>/work          # 人读表格
    python3 status.py --root <分类>/work --json   # 机器读，供批处理挑选待办项目

入库件与产物分在两个根（见 `_paths.py` / kid-english/README.md §5）：
    work 根 = <分类>/work/pageNNN/   入库件
    tmp  根 = <分类>/tmp/pageNNN/    产物（缺省 <root>/../tmp，可用 --tmp 覆盖）

阶段定义见 references/staged-generation.md：
    G1 剧本与简报   [work] script_v2.md + brief.json
    G2 角色定妆     [work] character/ref.png + [tmp] character/{turnaround,expressions}.png
    G3 分镜图       [tmp] storyboard/shotNN.png（数量对齐 brief.shots）+ sheet.png
                    [work] storyboard/qa.json（逐镜体检，人工记账，入库）
    G4 视频片段     [tmp] clips/shotNN.mp4（>100KB 才算数）
    G5 字幕/配音/合成 [tmp] final/movie.mp4
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _paths  # noqa: E402

CHARACTER_FILES = ("turnaround.png", "expressions.png", "ref.png")
MIN_CLIP_BYTES = 100_000


def inspect(project: Path, tmp: Path) -> dict:
    """project = work 根下的页目录（入库件）；tmp = 同一页的产物目录（tmp 根下）。"""
    brief = project / "brief.json"
    shots: list[str] = []
    if brief.is_file():
        try:
            data = json.loads(brief.read_text(encoding="utf-8"))
            shots = [s.get("id", "") for s in data.get("shots", []) if s.get("id")]
        except (json.JSONDecodeError, AttributeError, TypeError) as exc:
            print(f"  [警告] {brief} 解析失败：{exc}", file=sys.stderr)

    char_dir, prod_char = project / "character", tmp / "character"
    chars = [name for name in CHARACTER_FILES
             if (char_dir / name).is_file() or (prod_char / name).is_file()]

    sb_dir = tmp / "storyboard"
    boards = [sid for sid in shots if (sb_dir / f"{sid}.png").is_file()] if shots else []

    qa_summary: dict = {}
    qa_path = project / "storyboard" / "qa.json"
    if qa_path.is_file():
        try:
            qa_summary = (json.loads(qa_path.read_text(encoding="utf-8")) or {}).get("summary") or {}
        except json.JSONDecodeError as exc:
            print(f"  [警告] {qa_path} 解析失败：{exc}", file=sys.stderr)

    clip_dir = tmp / "clips"
    clips = [sid for sid in shots
             if (clip_dir / f"{sid}.mp4").is_file()
             and (clip_dir / f"{sid}.mp4").stat().st_size > MIN_CLIP_BYTES] if shots else []

    return {
        "project": project.name,
        "path": str(project),
        "tmp": str(tmp),
        "script": (project / "script_v2.md").is_file(),
        "brief": brief.is_file(),
        "shots": len(shots),
        "character": len(chars),
        "character_files": chars,
        "storyboard": len(boards),
        "sheet": (sb_dir / "sheet.png").is_file(),
        "qa": bool(qa_summary),
        "qa_pass": qa_summary.get("pass"),
        "qa_fail": qa_summary.get("fail"),
        "qa_unknown": qa_summary.get("unknown"),
        "qa_failed_shots": qa_summary.get("failed") or [],
        "qa_accepted": qa_summary.get("accepted") or [],
        "clips": len(clips),
        "movie": (tmp / "final" / "movie.mp4").is_file(),
    }


def group_done(row: dict) -> dict:
    total = row["shots"]
    return {
        "G1": row["brief"] and row["script"],
        "G2": row["character"] == len(CHARACTER_FILES),
        "G3": bool(total) and row["storyboard"] == total,
        "G4": bool(total) and row["clips"] == total,
        "G5": row["movie"],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="含 pageNNN 子目录的目录")
    ap.add_argument("--glob", default="page*", help="项目目录匹配（默认 page*）")
    _paths.add_tmp_arg(ap)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    root = Path(args.root)
    tmp = _paths.tmp_root(root, args.tmp)
    projects = sorted(p for p in root.glob(args.glob) if p.is_dir())
    rows = []
    for project in projects:
        row = inspect(project, tmp / project.name)
        row["done"] = group_done(row)
        rows.append(row)

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    header = (f"{'项目':<10}{'G1剧本':<9}{'G2角色':<9}{'G3分镜':<12}{'G3质检':<16}"
              f"{'G4视频':<12}{'G5成片':<9}下一步")
    print(header)
    print("-" * 104)
    for row in rows:
        total = row["shots"] or "-"
        done = row["done"]
        marks = [("✅" if done[g] else "·") for g in ("G1", "G2", "G3", "G4", "G5")]
        g3 = f"{marks[2]} {row['storyboard']}/{total}"
        g4 = f"{marks[3]} {row['clips']}/{total}"
        if not row["qa"]:
            g3qa = "· 未体检"
        elif row["qa_fail"]:
            g3qa = f"❌ {row['qa_pass']}/{total}"
        elif row["qa_accepted"]:
            g3qa = f"✅ {row['qa_pass']}/{total} 接受{len(row['qa_accepted'])}"
        else:
            g3qa = f"✅ {row['qa_pass']}/{total}"
        if not done["G1"]:
            nxt = "写剧本/简报（G1，需 LLM）"
        elif not done["G2"]:
            nxt = f"gen_character.py（{row['character']}/3）"
        elif not done["G3"]:
            nxt = f"gen_storyboard.py（{row['storyboard']}/{total}）"
        elif not row["qa"]:
            nxt = "qa_storyboard.py（G3 逐镜体检）"
        elif row["qa_fail"]:
            nxt = "重出 " + ",".join(row["qa_failed_shots"][:3]) + "（--only --force）"
        elif row["qa_unknown"]:
            nxt = "复验未判定镜（qa_storyboard.py --only）"
        elif not done["G4"]:
            nxt = f"gen_clips.py（{row['clips']}/{total}）"
        elif not done["G5"]:
            nxt = "字幕/配音/合成（G5）"
        else:
            nxt = "完成"
        print(f"{row['project']:<10}{marks[0]:<9}{marks[1]:<9}{g3:<12}{g3qa:<16}{g4:<12}"
              f"{marks[4]:<9}{nxt}")
    return 0


if __name__ == "__main__":
    sys.exit(main())