#!/usr/bin/env python3
"""生成 G1–G3 复核页：把角色定妆图、分镜板、QA 不合格镜次汇总成一个自包含网页。

页面目录里的图片全部拷成同级的 .jpg（不建子目录、不用 ../ 相对路径），
这样 Macey 的静态文件服务直接按目录打开就能显示，不会出现"图片看不到"。

用法:
    python3 make_review.py --root <分类>/work --out <分类>/tmp/_review
    python3 make_review.py --root <分类>/work --out <分类>/tmp/_review --title "page003–page010 · G1–G3 复核"

读取（入库件在 work 根，产物在 tmp 根，见 `_paths.py`）：
    <root>/pageNNN/brief.json                    [work] 剧本简报（标题、镜数、时长、角色）
    <root>/pageNNN/storyboard/qa.json            [work] qa_storyboard.py 的体检报告（可选）
    <root>/pageNNN/character/ref.png             [work] 单角色参考图
    <tmp>/pageNNN/character/{turnaround,expressions}.png  [tmp] 三视图 / 表情
    <tmp>/pageNNN/storyboard/sheet.png           [tmp] 分镜板
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _paths  # noqa: E402

FLAG_COLOR = {"fail": "#c0392b", "unknown": "#b8860b", "ok": "#2e7d32", "accepted": "#8a7f76"}


def save_jpg(src: Path, dst: Path, max_side: int, quality: int = 88) -> bool:
    if not src.is_file():
        return False
    with Image.open(src) as im:
        im = im.convert("RGB")
        if max(im.size) > max_side:
            scale = max_side / max(im.size)
            im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, "JPEG", quality=quality)
    return True


def collect(root: Path, tmp: Path, skip: set[str]) -> list[dict]:
    projects = []
    for brief_path in sorted(root.glob("page*/brief.json")):
        page_dir = brief_path.parent
        if page_dir.name in skip:
            continue
        brief = json.loads(brief_path.read_text(encoding="utf-8"))
        qa_path = page_dir / "storyboard" / "qa.json"
        qa = json.loads(qa_path.read_text(encoding="utf-8")) if qa_path.is_file() else None
        shots = brief.get("shots", [])
        total = sum(float(s.get("duration", 0)) for s in shots)
        subs = sum(1 for s in shots if s.get("sub_en"))
        title = brief.get("title", page_dir.name)
        projects.append({
            "key": page_dir.name,
            "dir": page_dir,
            "tmp": tmp / page_dir.name,
            "title": title,
            "shots": shots,
            "count": len(shots),
            "duration": total,
            "subs": subs,
            "character": brief.get("character_name") or title.split("/")[0].strip(),
            "qa": qa,
        })
    return projects


def verdict_class(rec: dict | None) -> str:
    if rec is None or rec.get("ok") is None:
        return "unknown"
    if rec["ok"]:
        return "ok"
    return "accepted" if rec.get("accepted") else "fail"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--tmp", default="", help="产物根目录（缺省 <root>/../tmp）")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--skip", default="", help="逗号分隔的项目名，不放进页面（如 page002）")
    ap.add_argument("--sheet-side", type=int, default=2000)
    ap.add_argument("--char-side", type=int, default=900)
    ap.add_argument("--flag-side", type=int, default=1280)
    args = ap.parse_args()

    root, out = Path(args.root), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    projects = collect(root, _paths.tmp_root(root, args.tmp),
                       {s.strip() for s in args.skip.split(",") if s.strip()})
    if not projects:
        raise SystemExit(f"{root} 下没找到 page*/brief.json")

    total_shots = sum(p["count"] for p in projects)
    total_fail = 0
    total_unknown = 0
    total_accepted = 0

    for p in projects:
        k = p["key"]
        p["img"] = {}
        for name in ("turnaround", "expressions", "ref"):
            dst = out / f"{k}_{name}.jpg"
            src = (p["dir"] if name == "ref" else p["tmp"]) / "character" / f"{name}.png"
            if save_jpg(src, dst, args.char_side):
                p["img"][name] = dst.name
        dst = out / f"{k}_sheet.jpg"
        if save_jpg(p["tmp"] / "storyboard" / "sheet.png", dst, args.sheet_side):
            p["img"]["sheet"] = dst.name

        p["flagged"] = []
        qa = p["qa"] or {}
        for shot in p["shots"]:
            sid = shot["id"]
            rec = (qa.get("shots") or {}).get(sid)
            if rec is None or rec.get("ok") is True:
                continue
            cls = verdict_class(rec)
            total_fail += cls == "fail"
            total_unknown += cls == "unknown"
            total_accepted += cls == "accepted"
            dst = out / f"{k}_{sid}.jpg"
            ok = save_jpg(p["tmp"] / "storyboard" / f"{sid}.png", dst, args.flag_side)
            prev_dst = out / f"{k}_{sid}_prev.jpg"
            has_prev = save_jpg(p["tmp"] / "storyboard" / "_prev" / f"{sid}.png", prev_dst,
                                args.flag_side)
            p["flagged"].append({
                "id": sid, "cls": cls, "img": dst.name if ok else "",
                "prev": prev_dst.name if has_prev else "",
                "label": shot.get("label", ""), "scene": shot.get("scene", ""),
                "issues": rec.get("issues") or [], "rec": rec,
            })

    title = args.title or f"{projects[0]['key']}–{projects[-1]['key']} · G1–G3 复核"
    css = """
 body{margin:0;padding:32px 40px 80px;background:#faf7f2;color:#302c28;
      font:15px/1.6 -apple-system,"PingFang SC",Helvetica,sans-serif}
 h1{font-size:26px;margin:0 0 6px}
 .lead{color:#786f66;margin:0 0 8px}
 .toc{color:#8a8078;font-size:13px;margin:0 0 28px}
 .toc a{color:#8a8078}
 section{background:#fff;border:1px solid #e8e2da;border-radius:14px;padding:20px 24px;margin:0 0 28px}
 h2{font-size:19px;margin:0 0 4px}
 .meta{color:#8a8078;font-size:13px;margin:0 0 14px}
 .badge{display:inline-block;padding:1px 9px;border-radius:20px;color:#fff;font-size:12px;margin-left:6px}
 .row{display:flex;gap:14px;flex-wrap:wrap}
 figure{margin:0}
 .row figure{flex:1 1 240px;max-width:340px}
 img{width:100%;display:block;border-radius:10px;border:1px solid #eee7df}
 figcaption{font-size:12px;color:#8a8078;padding-top:6px}
 .wide{margin-top:18px}
 .flag{margin-top:22px;border-top:1px dashed #e8e2da;padding-top:16px}
 .flag h3{font-size:15px;margin:0 0 10px}
 .fitem{display:flex;gap:16px;align-items:flex-start;margin:0 0 16px;
        background:#fdf8f5;border:1px solid #f0e2da;border-radius:10px;padding:12px}
 .fitem img{flex:0 0 46%;max-width:560px}
 .fitem .prev{flex:0 0 26%;max-width:300px}
 .fitem .prev img{border-color:#e2d5cb;opacity:.9}
 .fitem .txt{flex:1 1 auto;font-size:13px;color:#4a443e}
 .fitem .txt b{color:#302c28}
 .fitem ul{margin:6px 0 0 18px;padding:0}
 .fitem li{margin:2px 0}
 .note{color:#786f66;font-size:12.5px}
"""
    parts = [f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>{css}</style></head><body>
<h1>{html.escape(title)}</h1>
<p class="lead">{len(projects)} 个项目 / {total_shots} 张分镜图。每张分镜图都过了视觉模型逐镜体检：
数主角只数、找多出来的动物和人类、查画面里的文字水印、比角色与参考图是否一致。</p>
<p class="lead">体检不合格 <b style="color:#c0392b">{total_fail}</b> 镜、未判定 {total_unknown} 镜、
已接受 {total_accepted} 镜，都单独放大列在各自项目下（已接受的附"重出前/重出后"对照）；
其余镜次只留分镜板，人工扫一眼整体感觉即可。</p>
<p class="toc">生成于 {time.strftime('%Y-%m-%d %H:%M')} · 跳转：""" +
             " ".join(f'<a href="#{p["key"]}">{p["key"]}</a>' for p in projects) + "</p>"]

    for p in projects:
        qa = p["qa"]
        s = (qa or {}).get("summary") or {}
        if qa:
            n_fail = s.get("fail", len(p["flagged"]))
            n_acc = len(s.get("accepted") or [])
            badge = (f'<span class="badge" style="background:{FLAG_COLOR["ok"]}">体检通过 {s.get("pass", 0)}</span>'
                     if not n_fail else
                     f'<span class="badge" style="background:{FLAG_COLOR["fail"]}">不合格 {n_fail}</span>')
            if n_acc:
                badge += (f'<span class="badge" style="background:{FLAG_COLOR["accepted"]}">'
                          f'已接受 {n_acc}</span>')
            if s.get("unknown"):
                badge += f'<span class="badge" style="background:{FLAG_COLOR["unknown"]}">未判定 {s["unknown"]}</span>'
            qa_line = f'<span class="note">视觉体检：{s.get("pass", 0)}/{s.get("total", p["count"])} 通过，'
            qa_line += (f'不合格 {", ".join(s.get("failed") or [])}。' if s.get("failed") else "无未处理的不合格镜。")
            if n_acc:
                qa_line += f'已接受 {", ".join(s["accepted"])}（景别比剧本松，用户已确认）。'
            qa_line += "</span>"
        else:
            badge, qa_line = ('<span class="badge" style="background:#8a8078">未体检</span>',
                              '<span class="note">还没有 qa.json，先跑 qa_storyboard.py。</span>')

        body = [f'<section id="{p["key"]}">',
                f'<h2>{html.escape(p["title"])}{badge}</h2>',
                f'<p class="meta">{p["key"]} · {p["count"]} 镜 / {p["duration"]:.1f} s · 字幕 {p["subs"]} 条 · 主角 {html.escape(p["character"])}</p>',
                f'<p class="meta">{qa_line}</p>',
                '<div class="row">']
        for name, cap in (("turnaround", "三视图"), ("expressions", "九宫格表情"), ("ref", "单角色参考图")):
            if p["img"].get(name):
                body.append(f'<figure><img loading="lazy" src="{p["img"][name]}"><figcaption>{cap}</figcaption></figure>')
        body.append("</div>")
        if p["img"].get("sheet"):
            body.append(f'<figure class="wide"><img loading="lazy" src="{p["img"]["sheet"]}">'
                        f'<figcaption>分镜板（{p["count"]} 镜）</figcaption></figure>')

        if p["flagged"]:
            n_hard = sum(1 for f in p["flagged"] if f["cls"] == "fail")
            head = (f'需要看的镜次（{len(p["flagged"])} 张）' if n_hard
                    else f'已接受的偏差（{len(p["flagged"])} 张，用户已确认，不影响 G4）')
            body.append(f'<div class="flag"><h3>{head}</h3>')
            for f in p["flagged"]:
                color = FLAG_COLOR[f["cls"]]
                tag = {"fail": "不合格", "accepted": "已接受"}.get(f["cls"], "未判定")
                img = f'<img loading="lazy" src="{f["img"]}">' if f["img"] else ""
                prev = (f'<figure class="prev"><img loading="lazy" src="{f["prev"]}">'
                        f'<figcaption>重出前</figcaption></figure>') if f.get("prev") else ""
                issues = "".join(f"<li>{html.escape(str(i))}</li>" for i in f["issues"])
                rec = f["rec"] or {}
                stats = (f'主角数 {rec.get("count")} · 其它动物 {rec.get("others") or "无"} · '
                         f'朝向 {rec.get("facing")}（剧本 {rec.get("expected_facing") or "未指定"}） · '
                         f'与参考图 {rec.get("consistency")} · 场景相符度 {rec.get("scene_match")}')
                body.append(
                    f'<div class="fitem">{img}{prev}<div class="txt">'
                    f'<b>{f["id"]}</b> · {html.escape(f["label"])} '
                    f'<span class="badge" style="background:{color}">{tag}</span><br>'
                    f'<span class="note">{html.escape(stats)}</span>'
                    f'<ul>{issues}</ul></div></div>')
            body.append("</div>")
        body.append("</section>")
        parts.append("\n".join(body))

    parts.append("</body></html>")
    index = out / "index.html"
    index.write_text("\n".join(parts), encoding="utf-8")

    files = sorted(f for f in out.iterdir() if f.suffix == ".jpg")
    print(f"已写入 {index}（{len(projects)} 个项目，{total_shots} 镜，不合格 {total_fail}，未判定 {total_unknown}）")
    print(f"同级图片 {len(files)} 张，共 {sum(f.stat().st_size for f in files) / 1e6:.1f} MB")
    for f in sorted(out.iterdir()):
        if f.is_file() and not re.search(r"\.(html|jpg)$", f.name) and f.name != "HANDOFF_G4.md":
            print(f"  保留：{f.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())