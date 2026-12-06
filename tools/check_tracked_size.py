#!/usr/bin/env python3
"""入库清单自检：打印「将入库的文件数 / 总体积 / 最大的 10 个文件」（见 kid-english/README.md §6.4）。

「将入库」= 已跟踪 + 未忽略的未跟踪文件（即 `git add -A` 之后会进库的那批）。
软链（共用角色锚点 `work/pageNNN/character/ref.png`）只算链接自身的字节，不重复计实体（见 §5.1）。

用法:
    python3 kid-english/tools/check_tracked_size.py            # 全部
    python3 kid-english/tools/check_tracked_size.py --limit 20 # 多看几个大文件
    python3 kid-english/tools/check_tracked_size.py --json     # 机器读

首次提交前必跑；日常在提交前跑一次，能提前发现「产物被误放行」。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

WARN_MB = 5  # 与 .githooks/pre-commit 的闸门一致


def repo_root() -> Path:
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit("不在 git 仓库里")
    return Path(out.stdout.strip())


def candidate_files(root: Path) -> list[str]:
    """已跟踪 + 未忽略的未跟踪文件。"""
    out = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root, capture_output=True, text=True, check=True)
    return [p for p in out.stdout.split("\0") if p]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10, help="列出最大的前 N 个文件")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    root = repo_root()
    files = candidate_files(root)

    sizes: list[tuple[int, str]] = []
    links = 0
    for rel in files:
        p = root / rel
        try:
            if p.is_symlink():
                # 软链（如共用角色锚点 work/pageNNN/character/ref.png）只算链接自身的字节，
                # 不按目标实体算 —— 否则体积会被重复计 N 遍。见 kid-english/README.md §5.1
                sizes.append((p.lstat().st_size, rel))
                links += 1
            else:
                sizes.append((p.stat().st_size, rel))
        except OSError:
            continue
    sizes.sort(reverse=True)
    total = sum(s for s, _ in sizes)
    big = [(s, r) for s, r in sizes if s > WARN_MB * 1024 * 1024]

    # 按顶层目录归类，方便看出体积来自哪一层
    by_top: dict[str, list[int]] = {}
    for s, rel in sizes:
        by_top.setdefault(rel.split("/")[0], []).append(s)

    if args.json:
        print(json.dumps({
            "files": len(sizes),
            "symlinks": links,
            "total_bytes": total,
            "over_limit": [{"path": r, "mb": round(s / 1048576, 2)} for s, r in big],
            "top": [{"path": r, "mb": round(s / 1048576, 2)} for s, r in sizes[:args.limit]],
            "by_top": {k: {"files": len(v), "mb": round(sum(v) / 1048576, 2)}
                       for k, v in sorted(by_top.items())},
        }, ensure_ascii=False, indent=2))
        return 0

    print(f"将入库：{len(sizes)} 个文件，合计 {total / 1048576:.1f} MB"
          + (f"（其中软链 {links} 个，只算链接自身字节）" if links else ""))
    print("\n按顶层目录：")
    for k, v in sorted(by_top.items(), key=lambda kv: -sum(kv[1])):
        print(f"  {k:<28} {len(v):>6} 文件  {sum(v) / 1048576:>9.1f} MB")
    print(f"\n最大的 {min(args.limit, len(sizes))} 个文件：")
    for s, rel in sizes[:args.limit]:
        flag = "  ⚠ 超闸门" if s > WARN_MB * 1024 * 1024 else ""
        print(f"  {s / 1048576:>8.2f} MB  {rel}{flag}")
    if big:
        print(f"\n⚠ 有 {len(big)} 个文件超过 {WARN_MB} MB 闸门：提交会被 pre-commit 拒绝，"
              f"除非路径在素材白名单里。")
    else:
        print(f"\n✅ 没有超过 {WARN_MB} MB 的文件。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())