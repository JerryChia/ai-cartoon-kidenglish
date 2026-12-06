#!/usr/bin/env python3
"""角色锚点盘点（**只读**，不搬文件、不改链接）：按内容 sha256 找出"多页共用同一张 ref.png"的组。

为什么需要：改锚点、重出锚点时容易只改一页、漏掉同组的其余页。本脚本只做一件事：把共用关系列出来，
它不会移动/删除/链接任何文件。写入侧（建共享锚点、挂软链、回滚）在 `anchor.py`；
约定见 kid-english/README.md §5.1（多页共用 → 实体在 `work/characters/<id>.png`，页内是相对软链）。

用法:
    python3 anchor_audit.py --root <分类>/work
    python3 anchor_audit.py --root <分类>/work --out <分类>/work/_audit/anchor_duplicates.md
    python3 anchor_audit.py --root <分类>/work --json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REL_ANCHOR = Path("character/ref.png")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect(root: Path) -> dict:
    pages: dict[str, dict] = {}
    groups: dict[str, list[str]] = {}
    for page_dir in sorted(p for p in root.glob("page*") if p.is_dir()):
        ref = page_dir / REL_ANCHOR
        if ref.is_symlink():
            # 只读盘点：软链按解出来的内容算，但明确标出来（当前约定不使用软链）
            info = {"symlink": True, "path": str(ref)}
        elif ref.is_file():
            info = {"symlink": False, "path": str(ref)}
        else:
            pages[page_dir.name] = {"missing": True}
            continue
        try:
            info["sha"] = sha256(ref)
            info["size"] = ref.stat().st_size
        except OSError as exc:
            pages[page_dir.name] = {"missing": True, "error": str(exc)}
            continue
        pages[page_dir.name] = info
        groups.setdefault(info["sha"], []).append(page_dir.name)
    return {"root": root, "pages": pages, "groups": groups}


def report(root: Path) -> dict:
    data = collect(root)
    shared, local = [], []
    for sha, pages in data["groups"].items():
        size = data["pages"][pages[0]].get("size", 0)
        linked = all(data["pages"][p].get("symlink") for p in pages)
        item = {"sha256": sha, "pages": pages, "count": len(pages),
                "size_mb": round(size / 1048576, 2),
                "linked": linked,
                # 已挂软链 = 磁盘上只有一份实体，没有"重复占用"
                "waste_mb": 0 if linked else round((len(pages) - 1) * size / 1048576, 2)}
        (shared if len(pages) > 1 else local).append(item)
    shared.sort(key=lambda i: -i["count"])
    return {
        "root": str(root),
        "pages_with_anchor": sum(len(v) for v in data["groups"].values()),
        "pages_missing_anchor": sum(1 for i in data["pages"].values() if i.get("missing")),
        "shared_groups": shared,
        "local_pages": [p for i in local for p in i["pages"]],
        "symlinks": sorted(p for p, i in data["pages"].items() if i.get("symlink")),
    }


def to_markdown(rep: dict) -> str:
    lines = [
        "# 角色锚点共用关系（`anchor_audit.py` 生成的快照）",
        "",
        "本表只记录「哪几页其实是同一张图（sha256 相同）」—— 改锚点、重出锚点时别漏掉同组的其余页。",
        "约定（`kid-english/README.md` §5.1）：共用组的实体在 `work/characters/<id>.png`，页内是相对软链；",
        "只被一页用的锚点留在 `work/pageNNN/character/ref.png`。",
        "",
        f"- work 根：`{rep['root']}`",
        f"- 有锚点的页：{rep['pages_with_anchor']}；缺锚点：{rep['pages_missing_anchor']}",
        f"- 共用组：{len(rep['shared_groups'])} 组；独占锚点的页：{len(rep['local_pages'])}",
        "",
    ]
    if rep["shared_groups"]:
        lines += ["| 组 | 张数 | 单张 | 形态 | sha256（前 8） | 页 |",
                  "|:---|---:|---:|:---|:---|:---|"]
        for i, g in enumerate(rep["shared_groups"], 1):
            form = "共享软链（磁盘一份）" if g.get("linked") else f"各自实体（重复占用 {g['waste_mb']} MB）"
            lines.append(f"| {i} | {g['count']} | {g['size_mb']} MB | {form} | "
                         f"`{g['sha256'][:8]}` | {', '.join(g['pages'])} |")
    else:
        lines.append("没有多页共用的锚点。")
    if rep["symlinks"]:
        lines += ["", "⚠ 以下页的 `ref.png` 是软链（当前约定不使用软链）："
                  + ", ".join(rep["symlinks"])]
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="角色锚点共用关系盘点（只读）")
    ap.add_argument("--root", required=True, help="含 pageNNN 子目录的 work 根")
    ap.add_argument("--out", default="", help="可选：把 markdown 快照写到这个路径")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rep = report(Path(args.root))
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(to_markdown(rep), encoding="utf-8")
        print(f"快照已写：{out}")

    if args.json:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
        return 0

    print(f"work 根：{rep['root']}")
    print(f"有锚点的页：{rep['pages_with_anchor']}，缺锚点：{rep['pages_missing_anchor']}，"
          f"独占锚点的页：{len(rep['local_pages'])}")
    print(f"\n多页共用同一张锚点：{len(rep['shared_groups'])} 组")
    for i, g in enumerate(rep["shared_groups"], 1):
        form = "已挂软链（磁盘一份）" if g.get("linked") else f"各自实体（重复占用 {g['waste_mb']} MB，仅占本机磁盘）"
        print(f"  组{i}  {g['count']:>3} 页 × {g['size_mb']} MB  sha={g['sha256'][:8]}  {form}")
        print(f"       {' '.join(g['pages'])}")
    if rep["symlinks"]:
        print(f"\n⚠ 软链锚点（当前约定不使用）：{' '.join(rep['symlinks'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())