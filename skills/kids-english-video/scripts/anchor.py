#!/usr/bin/env python3
"""共享角色锚点：把多页共用的 `character/ref.png` 提到 `<work 根>/characters/`，页内挂**相对软链**。

规则（2026-10-19 用户定，见 kid-english/README.md §5.1）：

- **多页共用同一角色** → 实体只留一份 `work/characters/<id>.png`，各页 `work/pageNNN/character/ref.png`
  是指向它的相对软链 `../../characters/<id>.png`（相对路径，clone 到服务器后依然指得对）。
- **只被一页用的角色** → 原样留在 `work/pageNNN/character/ref.png`（页自包含）。
- 组由人指定（`--pages` 给页区间），脚本不猜；但**内容不同时会拦下来**，要改得显式加 `--force`。

子命令：
    list    列出 characters/ 下的锚点及各页引用数
    link    建/复用锚点并给一批页挂软链（缺省 dry-run，加 --apply 才写）
    unlink  回滚：把软链还原成实体副本（页内自包含，缺省 dry-run）
    check   体检：悬空软链 / 被展开成文本的软链 / 孤儿锚点 / 与实体不一致

用法:
    # 建锚点 + 挂链：page047_v2、page048–082 共用一个角色
    python3 anchor.py link --root <分类>/work --id child-fruitveg \\
            --pages page047_v2,page048-082 --from page048 --apply
    python3 anchor.py link --root <分类>/work --id child-vehicle --pages page083-102 --apply
    python3 anchor.py unlink --root <分类>/work --pages page083-102 --apply   # 反悔时回滚
    python3 anchor.py check  --root <分类>/work

只读盘点（哪几页共用同一张图）用 `anchor_audit.py`。
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import sys
from pathlib import Path

REL_ANCHOR = Path("character/ref.png")
REL_TARGET = "../../characters/{id}.png"
TEXT_LINK_MAX = 512  # 软链被展开成文本时的体积上限


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm_page(token: str) -> str:
    token = token.strip()
    if not token:
        raise ValueError("空的页名")
    m = re.fullmatch(r"(?:page)?(\d+)(.*)", token)
    if not m:
        raise ValueError(f"看不懂的页名：{token}")
    return f"page{int(m.group(1)):03d}{m.group(2)}"


def expand_pages(spec: str) -> list[str]:
    """'page047_v2,page048-082' / '47-82' → ['page047_v2','page048',…,'page082']。"""
    out: list[str] = []
    for token in re.split(r"[,\s]+", spec):
        if not token:
            continue
        m = re.fullmatch(r"(?:page)?(\d+)-(?:page)?(\d+)", token)
        if m:
            lo, hi = int(m.group(1)), int(m.group(2))
            if hi < lo:
                raise ValueError(f"页区间反了：{token}")
            out += [f"page{i:03d}" for i in range(lo, hi + 1)]
        else:
            out.append(norm_page(token))
    seen, uniq = set(), []
    for p in out:
        if p not in seen:
            seen.add(p)
            uniq.append(p)
    return uniq


def is_materialized_link(path: Path) -> bool:
    try:
        if path.is_symlink() or not path.is_file():
            return False
        if path.stat().st_size > TEXT_LINK_MAX:
            return False
        return path.read_text(encoding="utf-8", errors="ignore").strip().startswith(("../../", "../"))
    except OSError:
        return False


def anchor_path(root: Path, anchor_id: str) -> Path:
    return root / "characters" / f"{anchor_id}.png"


def plan_link(root: Path, anchor_id: str, pages: list[str], src_page: str) -> tuple[Path, list[dict]]:
    """算出每页要做什么；返回 (锚点路径, 动作表)。"""
    dst_anchor = anchor_path(root, anchor_id)
    # 锚点实体：已存在就用它；否则从 --from / 第一个有实体的页复制
    source = dst_anchor if dst_anchor.is_file() else None
    if source is None:
        for cand in ([src_page] if src_page else []) + pages:
            ref = root / cand / REL_ANCHOR
            if ref.is_file() and not ref.is_symlink():
                source = ref
                break
    if source is None:
        sys.exit("错误：找不到可用的锚点实体 —— 用 --from <page> 指定从哪一页取图，"
                 "或先让该页生成 character/ref.png")
    want = sha256(source)
    actions = []
    for page in pages:
        ref = root / page / REL_ANCHOR
        if not (root / page).is_dir():
            actions.append({"page": page, "action": "error", "detail": "页目录不存在"})
            continue
        if ref.is_symlink():
            target = os.readlink(ref)
            same = target == REL_TARGET.format(id=anchor_id)
            actions.append({"page": page, "action": "ok" if same else "relink",
                            "detail": f"当前 → {target}"})
        elif ref.is_file():
            got = sha256(ref)
            actions.append({"page": page, "action": "link",
                            "detail": "与锚点内容相同" if got == want
                            else f"⚠ 内容不同（{got[:8]} ≠ {want[:8]}）→ 会被换成锚点"})
        else:
            actions.append({"page": page, "action": "link", "detail": "原本没有 ref.png"})
    return source, actions


def cmd_list(args) -> int:
    root = Path(args.root)
    chars = root / "characters"
    if not chars.is_dir():
        print(f"{chars} 不存在：当前没有共享锚点（都用页内自包含的 ref.png）")
        return 0
    used: dict[str, list[str]] = {}
    for page_dir in sorted(p for p in root.glob("page*") if p.is_dir()):
        ref = page_dir / REL_ANCHOR
        if ref.is_symlink():
            used.setdefault(Path(os.readlink(ref)).stem, []).append(page_dir.name)
    print(f"共享锚点目录：{chars}")
    for f in sorted(chars.glob("*.png")):
        pages = used.get(f.stem, [])
        print(f"  {f.stem:<20} {f.stat().st_size / 1048576:>5.2f} MB  {len(pages):>3} 页"
              f"  {', '.join(pages[:4])}{' …' if len(pages) > 4 else ''}")
    return 0


def cmd_link(args) -> int:
    root = Path(args.root)
    pages = expand_pages(args.pages)
    source, actions = plan_link(root, args.id, pages, args.from_page)
    dst_anchor = anchor_path(root, args.id)
    print(f"work 根：{root}")
    print(f"锚点：characters/{args.id}.png（{'已存在' if dst_anchor.is_file() else '将从 ' + str(source) + ' 复制'}）")
    print(f"页（{len(pages)}）：{' '.join(pages)}")
    changed = [a for a in actions if a["action"] in ("link", "relink")]
    errors = [a for a in actions if a["action"] == "error"]
    risky = [a for a in actions if a["action"] == "link" and a["detail"].startswith("⚠")]
    for a in errors:
        print(f"  ✗ {a['page']}：{a['detail']}")
    for a in risky:
        print(f"  ⚠ {a['page']}：{a['detail']}")
    print(f"要改的页：{len(changed)}（已挂好 {len(actions) - len(changed) - len(errors)}）")
    if errors:
        sys.exit("有页目录不存在，未做任何修改")
    if risky and not args.force:
        sys.exit("有页的锚点内容与目标不同（上面 ⚠）：确认要替换请加 --force")
    if not args.apply:
        print("dry-run：加 --apply 才写盘")
        return 0

    dst_anchor.parent.mkdir(parents=True, exist_ok=True)
    if not dst_anchor.is_file():
        tmp = dst_anchor.with_suffix(".copying")
        shutil.copy2(source, tmp)
        tmp.rename(dst_anchor)
    want = sha256(dst_anchor)
    for a in changed:
        ref = root / a["page"] / REL_ANCHOR
        ref.parent.mkdir(parents=True, exist_ok=True)
        if ref.is_symlink() or ref.exists():
            ref.unlink()
        ref.symlink_to(REL_TARGET.format(id=args.id))
        got = sha256(ref)
        if got != want:
            sys.exit(f"✗ 校验失败：{a['page']} 解出来的内容与锚点不一致")
    print(f"✓ {len(changed)} 页已挂链 → characters/{args.id}.png（sha {want[:8]}，已逐页校验）")
    return 0


def cmd_unlink(args) -> int:
    root = Path(args.root)
    pages = expand_pages(args.pages)
    targets = [p for p in pages if (root / p / REL_ANCHOR).is_symlink()]
    print(f"要还原成实体副本的页：{len(targets)}")
    for p in targets:
        print(f"  {p}  ←  {os.readlink(root / p / REL_ANCHOR)}")
    if not args.apply:
        print("dry-run：加 --apply 才写盘")
        return 0
    for p in targets:
        ref = root / p / REL_ANCHOR
        src = ref.resolve()
        tmp = ref.parent / ".ref.restore.tmp"
        shutil.copy2(src, tmp)     # 先复制到临时名，绝不穿过软链写回实体
        ref.unlink()
        tmp.rename(ref)
        if sha256(ref) != sha256(src):
            sys.exit(f"✗ 校验失败：{p}")
    print(f"✓ {len(targets)} 页已还原为实体副本（characters/ 未动，确认无用后可删）")
    return 0


def cmd_check(args) -> int:
    root = Path(args.root)
    chars = root / "characters"
    errors, warns, shared, local = [], [], [], []
    used: set[str] = set()
    for page_dir in sorted(p for p in root.glob("page*") if p.is_dir()):
        ref = page_dir / REL_ANCHOR
        page = page_dir.name
        if ref.is_symlink():
            if not ref.exists():
                errors.append(f"{page}：软链悬空 → {os.readlink(ref)}")
                continue
            target = os.readlink(ref)
            if not target.startswith("../../characters/"):
                warns.append(f"{page}：软链不是指向 characters/ 的相对路径 → {target}")
            anchor = chars / Path(target).name
            if anchor.is_file() and sha256(ref) != sha256(anchor):
                errors.append(f"{page}：解出来的内容与 {anchor.name} 不一致")
            used.add(Path(target).name)
            shared.append(page)
        elif ref.is_file():
            if is_materialized_link(ref):
                errors.append(f"{page}：软链被展开成了文本文件（clone 时 core.symlinks=false？）")
            local.append(page)
    anchors = sorted(chars.glob("*.png")) if chars.is_dir() else []
    for f in anchors:
        if f.name not in used:
            warns.append(f"characters/{f.name} 没有任何页引用（孤儿锚点）")
    print(f"work 根：{root}")
    print(f"  共享锚点：{len(shared)} 页引用（{len(used)} 个锚点）；页内自包含：{len(local)} 页")
    for w in warns:
        print(f"  ⚠ {w}")
    for e in errors:
        print(f"  ✗ {e}")
    if not warns and not errors:
        print("  ✅ 锚点链接正常")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="共享角色锚点：提到 characters/ + 页内相对软链")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="列出共享锚点与引用页数")
    p_list.add_argument("--root", required=True)
    p_list.set_defaults(func=cmd_list)

    p_link = sub.add_parser("link", help="建/复用锚点并挂软链")
    p_link.add_argument("--root", required=True)
    p_link.add_argument("--id", required=True, help="锚点 id（characters/<id>.png）")
    p_link.add_argument("--pages", required=True, help="页清单：page048-082 / page047_v2,page048 …")
    p_link.add_argument("--from", dest="from_page", default="",
                        help="锚点实体从哪一页取（缺省：页清单里第一个有实体的页）")
    p_link.add_argument("--force", action="store_true", help="允许替换内容不同的锚点")
    p_link.add_argument("--apply", action="store_true", help="真的写盘（缺省 dry-run）")
    p_link.set_defaults(func=cmd_link)

    p_un = sub.add_parser("unlink", help="回滚：软链还原成实体副本")
    p_un.add_argument("--root", required=True)
    p_un.add_argument("--pages", required=True)
    p_un.add_argument("--apply", action="store_true")
    p_un.set_defaults(func=cmd_unlink)

    p_check = sub.add_parser("check", help="体检锚点链接")
    p_check.add_argument("--root", required=True)
    p_check.set_defaults(func=cmd_check)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())