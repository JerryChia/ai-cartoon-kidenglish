#!/usr/bin/env python3
"""生成整批项目的进度看板（一个自包含 HTML，左侧项目列表 + 右侧 G1–G5 详情）。

看板放在**分类目录根** `<分类>/index.html`，引用的路径都带根前缀（`work/page003/page003.png`、
`tmp/page003/final/movie.mp4`），全在同一个静态服务目录下 —— 不用 `../` 上级路径
（服务只暴露所给目录，上级路径会 404，见 pitfalls.md #24），打开方式：把**分类目录**交给静态服务。

入库件在 work 根、产物在 tmp 根（见 `_paths.py` / kid-english/README.md §5），
所以路径必须带 `work/` / `tmp/` 前缀，别写成同级子目录。

各阶段的完成判定**直接复用 `status.py` 的 inspect()/group_done()**，看板只负责渲染，
避免"两个地方各写一套完成标准"。`status.py` 改了字段，这里跟着改展示即可。

用法:
    python3 make_progress.py --root <分类>/work                    # 生成 <分类>/index.html
    python3 make_progress.py --root <分类>/work --tmp <tmp 根>      # 产物根缺省 <root>/../tmp
    python3 make_progress.py --root <分类>/work --title "英语启蒙视频 · 进度看板"
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import _paths  # noqa: E402
import status  # noqa: E402

GROUPS = ("G1", "G2", "G3", "G4", "G5")
GROUP_NAME = {"G1": "剧本与简报", "G2": "角色定妆", "G3": "分镜图", "G4": "视频片段", "G5": "字幕/配音/成片"}
MIN_CLIP_BYTES = 100_000


def page_topics(root: Path) -> dict[str, dict]:
    """从 pages_data.json 读每页主题（原始文案表），没有就返回空。"""
    data_path = root / "pages_data.json"
    if not data_path.is_file():
        return {}
    out = {}
    for item in json.loads(data_path.read_text(encoding="utf-8")):
        num = item.get("page")
        if num is None:
            continue
        out[f"page{int(num):03d}"] = {
            "cn_animal": item.get("cn_animal", ""),
            "en_animal": item.get("en_animal", ""),
        }
    return out


def load_tags(root: Path) -> dict[str, str]:
    """读 `tags.js`（`const TAGS = {"page001": "#英语启蒙动画 …", …}`），返回 key→标签串。

    文件缺失或解析失败时返回空 dict，不让看板生成崩在标签上。
    """
    p = root / "tags.js"
    if not p.is_file():
        return {}
    text = p.read_text(encoding="utf-8")
    m = re.search(r"const\s+TAGS\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        return {}
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError:
        return {}
    return {k: str(v) for k, v in data.items() if v}


def tag_for(tags_map: dict[str, str], key: str) -> str:
    """取标签；变体目录（page047_v2 / page034b）回退到主号标签。"""
    if key in tags_map:
        return tags_map[key]
    base = re.sub(r"_v\d+$", "", key)          # page047_v2 -> page047
    base = re.sub(r"[a-z]$", "", base)          # page034b -> page034
    return tags_map.get(base, "")


def parse_script(path: Path) -> dict:
    """从 script_v2.md 抽标题 / 元信息 / 幕结构 / 矛盾清单，正文原样带上供折叠查看。"""
    if not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = next((ln[2:].strip() for ln in lines if ln.startswith("# ")), "")
    meta = [ln[2:].strip() for ln in lines if ln.startswith("> ")]
    acts = [ln[4:].strip() for ln in lines if ln.startswith("### ")]
    conflicts: list[str] = []
    in_table = False
    for ln in lines:
        if "矛盾" in ln and ln.startswith("#"):
            in_table = True
            continue
        if in_table and ln.startswith("#"):
            break
        if in_table and ln.startswith("|"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            if len(cells) >= 3 and not set(cells[0]) <= set("-: "):
                conflicts.append(f"{cells[1]}｜{cells[2][:80]}")
    return {"title": title, "meta": meta[:5], "acts": acts, "conflicts": conflicts[:8],
            "chars": len(text), "text": text}


def clip_info(work: Path, tmp: Path, shot_ids: list[str]) -> dict:
    """work = 页的入库件目录（只为取页名）；tmp = 页的产物目录（clips/review 在这）。"""
    cdir = tmp / "clips"
    have, missing = [], []
    for sid in shot_ids:
        f = cdir / f"{sid}.mp4"
        (have if f.is_file() and f.stat().st_size > MIN_CLIP_BYTES else missing).append(sid)
    review = tmp / "review" / "all_clips.png"
    return {
        "have": len(have), "missing": missing,
        "bytes": sum((cdir / f"{s}.mp4").stat().st_size for s in have),
        "review": f"{TMP_PREFIX}/{work.name}/review/all_clips.png" if review.is_file() else "",
    }


def probe_duration(path: Path) -> float | None:
    try:
        res = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=nw=1:nk=1", str(path)],
                             capture_output=True, text=True, timeout=20)
        return round(float(res.stdout.strip()), 1)
    except Exception:  # noqa: BLE001
        return None


def g5_info(tmp: Path) -> dict:
    subs = sorted((tmp / "subs").glob("shot*.png")) if (tmp / "subs").is_dir() else []
    voice = sorted((tmp / "voice").glob("*.wav")) if (tmp / "voice").is_dir() else []
    music = (tmp / "music" / "bgm.wav")
    parts = sorted((tmp / "parts").glob("*.mp4")) if (tmp / "parts").is_dir() else []
    mp4, mkv = tmp / "final" / "movie.mp4", tmp / "final" / "movie.mkv"
    return {
        "subs": len(subs), "ass": (tmp / "subs" / "movie.ass").is_file(),
        "voice": len(voice), "music": music.is_file(), "parts": len(parts),
        "mp4": mp4.stat().st_size if mp4.is_file() else 0,
        "mkv": mkv.stat().st_size if mkv.is_file() else 0,
        "duration": probe_duration(mp4) if mp4.is_file() else None,
    }


# 看板里 work/ 与 tmp/ 的相对前缀：由 set_prefixes() 按输出位置算，
# 支持「产物统一在 kid-english/tmp/<系列>/」的布局（此时前缀是 ../tmp/<系列>）。
WORK_PREFIX = "work"
TMP_PREFIX = "tmp"


def set_prefixes(work_root: Path, tmp_root: Path, out: Path) -> None:
    """按看板输出位置计算 work/ 与 tmp/ 的相对前缀（POSIX 分隔符）。"""
    global WORK_PREFIX, TMP_PREFIX
    base = out.parent
    WORK_PREFIX = Path(os.path.relpath(work_root, base)).as_posix()
    TMP_PREFIX = Path(os.path.relpath(tmp_root, base)).as_posix()


def video_info(work: Path, tmp: Path, key: str) -> dict | None:
    """成片信息（给「总览」用）：播放地址 / 封面 / 生成时间 / 体积。"""
    mp4 = tmp / "final" / "movie.mp4"
    if not mp4.is_file():
        return None
    poster = f"{WORK_PREFIX}/{key}/{key}.png" if (work / f"{key}.png").is_file() else ""
    return {"src": f"{TMP_PREFIX}/{key}/final/movie.mp4", "poster": poster,
            "mtime": round(mp4.stat().st_mtime, 1), "size": mp4.stat().st_size}


def load_cuts(root: Path) -> dict[str, dict]:
    """读 `_audit/voice_cuts.json`（audit_voice_cuts.py 产出）：配音顺延明细，没有就返回空。

    每页：fixed=旧版会被切、现在顺延/变速后念完整的句子；residual=顺延后仍被片尾切掉的句子。
    """
    p = root / "_audit" / "voice_cuts.json"
    if not p.is_file():
        return {}
    return json.loads(p.read_text(encoding="utf-8")).get("pages", {})


def source_topics(root: Path) -> dict[int, dict]:
    """读 `ref/pdf_pages/topics.json`（102 页拆页索引）：未开工页也能列进看板。"""
    p = root.parent / "ref" / "pdf_pages" / "topics.json"
    if not p.is_file():
        return {}
    out: dict[int, dict] = {}
    for it in json.loads(p.read_text(encoding="utf-8")):
        out[int(it["page"])] = it
    return out


def src_preview(tmp: Path, num: int) -> str:
    """拆页图在看板里的相对路径（产物根下的 `<分类>/tmp/_source/pNNN.png`）。"""
    rel = f"{TMP_PREFIX}/_source/p{num:03d}.png"
    return rel if (tmp / rel).exists() else ""


def empty_project(tmp: Path, num: int, topic: dict) -> dict:
    """未开工页：各阶段全空，标题/分组取自拆页索引。"""
    key = f"page{num:03d}"
    name, en = topic.get("name", ""), topic.get("en", "")
    return {
        "key": key, "num": num, "started": False,
        "title": " / ".join(filter(None, [name, en])) or "（未命名）",
        "cn_animal": name, "en_animal": en,
        "cat": topic.get("cat", ""), "sub": topic.get("sub", ""),
        "poster": "", "src": src_preview(tmp, num), "video": None, "tags": "",
        "shots": 0, "duration": 0, "subs_lines": 0, "character_name": "",
        "done": {g: False for g in GROUPS},
        "G1": {"script": False, "brief": False, "title": "", "meta": [], "acts": [],
               "conflicts": [], "chars": 0, "text": ""},
        "G2": {"have": 0, "total": 3, "files": []},
        "G3": {"have": 0, "total": 0, "sheet": "", "qa": None},
        "G4": {"have": 0, "missing": [], "bytes": 0, "review": "", "total": 0},
        "G5": {"subs": 0, "ass": False, "voice": 0, "music": False, "parts": 0,
               "mp4": 0, "mkv": 0, "duration": None, "total": 0},
        "cuts": {"cuts": [], "total": 0},
    }


def load_groups(root: Path) -> dict[int, dict]:
    """读 `ref/pdf_pages/groups.json`：同一类页（必须一起考虑）的注册表。"""
    p = root.parent / "ref" / "pdf_pages" / "groups.json"
    if not p.is_file():
        return {}
    out: dict[int, dict] = {}
    for g in json.loads(p.read_text(encoding="utf-8")).get("groups", []):
        for num in g.get("pages", []):
            out[int(num)] = {
                "id": g["id"], "name": g["name"],
                "others": [f"page{x:03d}" for x in g["pages"] if x != num],
                "note": g.get("note", ""),
            }
    return out


def collect(root: Path, tmp: Path, topics: dict[str, dict],
            tags_map: dict[str, str] | None = None) -> list[dict]:
    src_topics = source_topics(root)
    cuts_map = load_cuts(root)
    tags_map = tags_map or {}
    dirs = {p.name: p for p in root.glob("page*") if p.is_dir() and re.sub(r"\D", "", p.name)}
    have_dir = {int(re.sub(r"\D", "", n)) for n in dirs}
    projects = []
    # 变体目录（page034b / page047_v2）与主号同号，必须按目录名逐个列，
    # 不能按页号去重，否则同号的两个目录只会剩下一个。
    for key in sorted(dirs, key=lambda n: (int(re.sub(r"\D", "", n)), n)):
        project = dirs[key]
        num = int(re.sub(r"\D", "", key))
        topic_src = src_topics.get(num, {})
        prod = tmp / project.name
        row = status.inspect(project, prod)
        done = status.group_done(row)
        key = project.name
        brief = {}
        if row["brief"]:
            brief = json.loads((project / "brief.json").read_text(encoding="utf-8"))
        shot_ids = [s.get("id", "") for s in brief.get("shots", []) if s.get("id")]
        topic = topics.get(key, {})
        title = (brief.get("title")
                 or " / ".join(filter(None, [topic.get("cn_animal"), topic.get("en_animal")]))
                 or " / ".join(filter(None, [topic_src.get("name"), topic_src.get("en")]))
                 or "（未命名）")

        script = parse_script(project / "script_v2.md")
        qa = {}
        if row["qa"]:
            qa = json.loads((project / "storyboard" / "qa.json").read_text(encoding="utf-8"))
        g3_issues = {}
        for sid in (qa.get("summary", {}).get("failed") or []) + (qa.get("summary", {}).get("accepted") or []):
            rec = (qa.get("shots") or {}).get(sid) or {}
            g3_issues[sid] = {"issues": rec.get("issues") or [], "accepted": bool(rec.get("accepted"))}

        video = video_info(project, prod, key)
        # 截断试听要能播：成片不在（比如被改名/删掉）就先不列，免得点开是死链
        cuts = cuts_map.get(key) or {}
        if not video:
            cuts = {}

        projects.append({
            "key": key,
            "num": int(re.sub(r"\D", "", key) or 0),
            # 「开工」= 任一阶段有产物。目录存在不算——102 页拆页后空目录一大堆。
            "started": any(done.values()),
            "title": title,
            "cn_animal": topic.get("cn_animal") or topic_src.get("name", ""),
            "en_animal": topic.get("en_animal") or topic_src.get("en", ""),
            "cat": topic_src.get("cat", ""),
            "sub": topic_src.get("sub", ""),
            "poster": f"{WORK_PREFIX}/{key}/{key}.png" if (project / f"{key}.png").is_file() else "",
            "src": src_preview(tmp, int(re.sub(r"\D", "", key) or 0)),
            "video": video,
            "tags": tag_for(tags_map, key),
            "shots": len(shot_ids),
            "duration": round(sum(float(s.get("duration", 0)) for s in brief.get("shots", [])), 1),
            "subs_lines": row.get("subs_lines") if "subs_lines" in row else
                          sum(1 for s in brief.get("shots", []) if s.get("sub_en")),
            "character_name": (brief.get("character", "").split(",")[0] or "").strip(),
            "done": done,
            "G1": {"script": row["script"], "brief": row["brief"], **script},
            "G2": {"have": row["character"], "total": 3,
                   # ref.png 是入库件（work），三视图/表情是产物（tmp）
                   "files": [(f"{WORK_PREFIX}/{key}/character/{n}" if n == "ref.png"
                              else f"{TMP_PREFIX}/{key}/character/{n}") for n in row["character_files"]]},
            "G3": {"have": row["storyboard"], "total": len(shot_ids),
                   "sheet": f"{TMP_PREFIX}/{key}/storyboard/sheet.png" if row["sheet"] else "",
                   "qa": {"pass": row["qa_pass"], "fail": row["qa_fail"],
                          "unknown": row["qa_unknown"], "accepted": row["qa_accepted"],
                          "issues": g3_issues} if row["qa"] else None},
            "G4": {**clip_info(project, prod, shot_ids), "total": len(shot_ids)},
            "G5": {**g5_info(prod), "total": len(shot_ids)},
            "cuts": {"fixed": cuts.get("fixed", []), "residual": cuts.get("residual", []),
                     "shifted": cuts.get("shifted", 0), "max_shift": cuts.get("max_shift", 0),
                     "sped": cuts.get("sped", 0), "max_tempo": cuts.get("max_tempo", 1.0),
                     "stale": bool(cuts.get("stale")), "duration": cuts.get("duration")},
        })
    # 只有 topics.json 索引、目录还没建的页（未开工）
    for num in sorted(set(src_topics) - have_dir):
        projects.append(empty_project(tmp, num, src_topics[num]))
    gmap = load_groups(root)
    for pr in projects:
        pr["group"] = gmap.get(pr["num"], {})
    return projects


CSS = """
*{box-sizing:border-box}
body{margin:0;background:#faf7f2;color:#302c28;
     font:14px/1.6 -apple-system,"PingFang SC",Helvetica,sans-serif}
.wrap{display:flex;min-height:100vh}
aside{width:330px;flex:0 0 330px;background:#fff;border-right:1px solid #ece5dd;
      height:100vh;overflow-y:auto;position:sticky;top:0}
aside h1{font-size:16px;margin:0;padding:16px 18px 4px}
aside .sub{color:#8a8078;font-size:12px;padding:0 18px 12px;border-bottom:1px solid #f0eae3}
.summary{padding:10px 18px;border-bottom:1px solid #f0eae3;font-size:12px;color:#6f665e}
.summary b{color:#302c28}
.pager{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:10px 18px;
       border-top:1px solid #f0eae3;background:#fff;position:sticky;bottom:0;z-index:2}
.pager button.pg{min-width:30px;height:28px;padding:0 8px;border:1px solid #ece5dd;background:#fdfcfb;
       color:#6f665e;border-radius:8px;font-size:12.5px;cursor:pointer}
.pager button.pg:hover:not(:disabled){background:#fdf3e8;border-color:#e8943e;color:#a9681f}
.pager button.pg.on{background:#e8943e;border-color:#e8943e;color:#fff;font-weight:600}
.pager button.pg.all{box-shadow:inset 0 -3px 0 #9cc79f}
.pager button.pg:disabled{opacity:.4;cursor:default}
.pager .pginfo{font-size:11.5px;color:#b0a69c;margin-left:2px;flex:1 0 100%}
.item{padding:11px 18px;border-bottom:1px solid #f5f0ea;cursor:pointer;display:flex;gap:10px}
.item:hover{background:#fdf9f4}
.item.on{background:#fdf3e8;box-shadow:inset 3px 0 0 #e8943e}
.item .no{flex:0 0 34px;color:#b0a69c;font-size:12px;padding-top:1px}
.item .body{flex:1 1 auto;min-width:0}
.item .t{font-size:13px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.item .a{color:#8a8078;font-size:12px}
.dots{display:flex;gap:4px;margin-top:5px}
.dot{width:26px;height:16px;border-radius:4px;font-size:10px;line-height:16px;text-align:center;
     background:#f1ece6;color:#b3a99f}
.dot.done{background:#e3f0e4;color:#2e7d32;font-weight:600}
.dot.part{background:#fdeedd;color:#c07a1c;font-weight:600}
main{flex:1 1 auto;padding:26px 34px 90px;min-width:0}
.head{display:flex;gap:20px;align-items:flex-start;margin-bottom:22px}
.head img{width:210px;border-radius:12px;border:1px solid #eee7df;flex:0 0 210px}
.head h2{margin:0 0 6px;font-size:22px}
.head .meta{color:#8a8078;font-size:13px}
.head .meta b{color:#4a443e}
.chips{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.gchip{font-size:10px;padding:1px 6px;border-radius:20px;background:#eaf1fb;color:#3b6ea5;
       font-weight:700;white-space:nowrap;align-self:center}
.gline{margin-top:8px;font-size:12px;line-height:1.5;color:#2f6b3f;background:#f0f8f1;
       border-left:3px solid #7fc08f;border-radius:4px;padding:6px 9px}
.gline .gnote{display:block;color:#5b7a63;margin-top:2px}
.chip{padding:3px 10px;border-radius:20px;font-size:12px;background:#f1ece6;color:#8a8078}
.chip.done{background:#e3f0e4;color:#2e7d32}
.chip.part{background:#fdeedd;color:#c07a1c}
.card{background:#fff;border:1px solid #ece5dd;border-radius:14px;padding:16px 20px;margin:0 0 16px}
.card h3{margin:0 0 4px;font-size:16px;display:flex;align-items:center;gap:8px}
.card .tag{font-size:11px;padding:2px 8px;border-radius:20px;background:#f1ece6;color:#8a8078;font-weight:400}
.card .tag.done{background:#e3f0e4;color:#2e7d32}
.card .tag.part{background:#fdeedd;color:#c07a1c}
.card .lead{color:#8a8078;font-size:12.5px;margin:0 0 12px}
.kv{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:6px 18px;font-size:13px}
.kv div{color:#6f665e}
.kv b{color:#302c28}
.row{display:flex;gap:12px;flex-wrap:wrap;margin-top:10px}
.row figure{margin:0;flex:1 1 200px;max-width:260px}
.row img{width:100%;border-radius:10px;border:1px solid #eee7df;display:block}
.row figcaption{font-size:12px;color:#8a8078;padding-top:4px}
.wide{margin-top:12px}
.wide img{width:100%;border-radius:10px;border:1px solid #eee7df;display:block}
ul.issues{margin:8px 0 0 18px;padding:0;font-size:13px;color:#6f665e}
ul.issues li{margin:2px 0}
ul.issues .who{color:#c0392b;font-weight:600}
ul.issues .who.acc{color:#8a7f76}
details{margin-top:10px;font-size:13px}
summary{cursor:pointer;color:#8a8078}
pre{background:#fbf8f4;border:1px solid #f0eae3;border-radius:10px;padding:12px;
    white-space:pre-wrap;font-size:12px;line-height:1.5;max-height:420px;overflow:auto}
.miss{color:#c0392b;font-size:12.5px}
.ok{color:#2e7d32}
.warn{color:#c07a1c}
.empty{color:#b0a69c}
video{width:100%;max-width:520px;border-radius:10px;border:1px solid #eee7df;margin-top:10px}
/* —— 总览：全部成片 —— */
.ovitem{margin:10px 18px;padding:10px 14px;border:1px solid #ece5dd;border-radius:12px;
        background:#fdfcfb;cursor:pointer;display:flex;gap:10px;align-items:center}
.ovitem:hover{background:#fdf3e8;border-color:#e8943e}
.ovitem.on{background:#fdf3e8;border-color:#e8943e;box-shadow:inset 3px 0 0 #e8943e}
.ovitem .n{font-size:14px;font-weight:700}
.ovitem .c{margin-left:auto;font-size:12px;color:#8a8078}
.vgrid{display:grid;grid-template-columns:repeat(var(--vcols,5),minmax(0,1fr));gap:14px;align-items:start}
/* 默认每行 5 个；窗口变窄自动降列。用户在看板上手选的列数走内联样式，优先级高于这里 */
@media (max-width:1680px){.vgrid{--vcols:4}}
@media (max-width:1320px){.vgrid{--vcols:3}}
@media (max-width:1020px){.vgrid{--vcols:2}}
@media (max-width:760px){.vgrid{--vcols:1}}
.vcard{background:#fff;border:1px solid #ece5dd;border-radius:14px;padding:10px 12px;
       display:flex;flex-direction:column;gap:6px;min-width:0}
.vcard .vt{font-size:13.5px;font-weight:600;display:flex;align-items:baseline;gap:6px}
.vcard .vt .pk{color:#e8943e;font-size:12.5px;font-weight:700;flex:0 0 auto}
.vcard .vt .tt{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.vcard .vm{color:#8a8078;font-size:11.5px;margin:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vcard video{width:100%;aspect-ratio:16/9;height:auto;object-fit:cover;border-radius:8px;
             border:1px solid #eee7df;margin-top:0;cursor:pointer;background:#000}
.vcard .vtags{font-size:10.5px;line-height:1.5;color:#8a8078;word-break:break-word;
              white-space:normal;cursor:text;user-select:text}
.vcard .vtagrow{display:flex;gap:6px;align-items:flex-start;margin-top:2px}
.vcard .vtagrow .vtags{flex:1 1 auto;min-width:0}
.vcard .copybtn{flex:0 0 auto;font-size:10.5px;padding:1px 7px;border:1px solid #ece5dd;
                background:#fdfcfb;color:#a9681f;border-radius:20px;cursor:pointer;white-space:nowrap}
.vcard .copybtn:hover{background:#fdf3e8;border-color:#e8943e}
.vcard .copybtn.ok{background:#e3f0e4;border-color:#9cc79f;color:#2e7d32}
.colpick{margin-left:auto;display:flex;gap:4px;align-items:center;font-size:12px;color:#8a8078}
.colpick button{min-width:26px;height:24px;padding:0 6px;border:1px solid #ece5dd;background:#fdfcfb;
                color:#6f665e;border-radius:7px;font-size:12px;cursor:pointer}
.colpick button:hover{background:#fdf3e8;border-color:#e8943e;color:#a9681f}
.colpick button.on{background:#e8943e;border-color:#e8943e;color:#fff;font-weight:600}
/* —— 配音截断试听 —— */
.cutlist{margin:10px 0 0;padding:0;list-style:none;font-size:12.5px;color:#6f665e}
.cutlist li{padding:5px 0;border-top:1px solid #f5f0ea}
.cutlist .cutline{display:block;color:#b0a69c;font-size:11.5px;margin-top:2px}
.cutlist .res{color:#c0392b}
.cutbtn{margin-left:6px;font-size:11.5px;padding:1px 8px;border:1px solid #ece5dd;background:#fdfcfb;
        color:#a9681f;border-radius:20px;cursor:pointer}
.cutbtn:hover{background:#fdf3e8;border-color:#e8943e}
"""

JS = """
const DATA = __DATA__;
const TMPP = DATA.tmpPrefix || 'tmp';
const PER = __PER__;
let pageIdx = 0;
let view = '';
const GN = {G1:'剧本与简报', G2:'角色定妆', G3:'分镜图', G4:'视频片段', G5:'字幕/配音/成片'};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function mark(done, part){
  if(done) return '<span class="chip done">完成</span>';
  if(part) return '<span class="chip part">进行中</span>';
  return '<span class="chip">未开始</span>';
}
// 复制该页抖音标签串；clipboard API 不可用时降级到临时 textarea 选区
function copyTags(btn){
  const text = btn.dataset.tags||'';
  const done = ()=>{ btn.classList.add('ok'); const old=btn.textContent; btn.textContent='已复制';
    setTimeout(()=>{btn.classList.remove('ok');btn.textContent=old;},1500); };
  if(navigator.clipboard && window.isSecureContext){
    navigator.clipboard.writeText(text).then(done).catch(()=>fallbackCopy(text,done));
  } else { fallbackCopy(text,done); }
}
function fallbackCopy(text,cb){
  const ta=document.createElement('textarea');
  ta.value=text; ta.style.position='fixed'; ta.style.opacity='0';
  document.body.appendChild(ta); ta.select();
  try{ document.execCommand('copy'); cb(); }catch(e){}
  document.body.removeChild(ta);
}
function pageOf(key){
  const i = DATA.projects.findIndex(p=>p.key===key);
  return i<0 ? 0 : Math.floor(i/PER);
}
function renderList(){
  const box = document.getElementById('list');
  const start = pageIdx*PER;
  const items = DATA.projects.slice(start, start+PER);
  box.innerHTML = items.map(p=>{
    const dots = ['G1','G2','G3','G4','G5'].map(g=>{
      const d = p.done[g], part = partial(p,g);
      return `<div class="dot ${d?'done':(part?'part':'')}">${g}</div>`;
    }).join('');
    return `<div class="item" data-k="${p.key}" id="it-${p.key}">
      <div class="no">${esc(p.key.replace('page','P'))}</div>
      <div class="body">
        <div class="t">${esc(p.title)}</div>
        <div class="a">${esc([p.cat,p.sub].filter(Boolean).join('·'))}${p.cat?' · ':''}${esc(p.cn_animal)}${p.en_animal?' / '+esc(p.en_animal):''}</div>
        <div class="dots">${dots}${p.group&&p.group.id?`<span class="gchip" data-g="${p.group.others[0]}">同组 ${p.group.others.map(k=>k.replace('page','P')).join('/')}</span>`:''}</div>
      </div></div>`;
  }).join('');
  box.querySelectorAll('.item').forEach(el=>el.onclick=()=>select(el.dataset.k));
  box.querySelectorAll('.gchip').forEach(el=>el.onclick=e=>{e.stopPropagation(); select(el.dataset.g);});
}
function renderPager(){
  const total = Math.max(1, Math.ceil(DATA.projects.length/PER));
  const el = document.getElementById('pager');
  const range = i => {
    const a = DATA.projects[i*PER], b = DATA.projects[Math.min((i+1)*PER, DATA.projects.length)-1];
    return `${a.key}–${b.key}`;
  };
  let h = `<button class="pg" data-i="${pageIdx-1}" ${pageIdx===0?'disabled':''}>‹</button>`;
  for(let i=0;i<total;i++){
    const all = DATA.projects.slice(i*PER,(i+1)*PER).every(p=>p.done.G5);
    h += `<button class="pg ${i===pageIdx?'on':''} ${all?'all':''}" data-i="${i}" title="${range(i)}">${i+1}</button>`;
  }
  h += `<button class="pg" data-i="${pageIdx+1}" ${pageIdx===total-1?'disabled':''}>›</button>`;
  h += `<span class="pginfo">第 ${pageIdx+1}/${total} 页 · ${range(pageIdx)}</span>`;
  el.innerHTML = h;
  el.querySelectorAll('button.pg').forEach(b=>b.onclick=()=>{
    const i = parseInt(b.dataset.i,10);
    if(isNaN(i) || i<0 || i>=total || i===pageIdx) return;
    pageIdx = i; renderList(); renderPager();
  });
}
function goPageOf(key){
  const pg = pageOf(key);
  if(pg===pageIdx) return;
  pageIdx = pg; renderList(); renderPager();
}
function partial(p, g){
  if(p.done[g]) return false;
  if(g==='G1') return p.G1.script || p.G1.brief;
  if(g==='G2') return p.G2.have>0;
  if(g==='G3') return p.G3.have>0;
  if(g==='G4') return p.G4.have>0;
  if(g==='G5') return p.G5.subs>0||p.G5.voice>0||p.G5.music||p.G5.parts>0||p.G5.mp4>0;
  return false;
}
function mb(n){return n? (n/1048576).toFixed(1)+' MB' : '';}
function g1(p){
  const d=p.G1;
  if(!d.script && !d.brief) return '<p class="empty">还没写剧本。需要先出 script_v2.md 与 brief.json。</p>';
  let h='<div class="kv">';
  h+=`<div>script_v2.md <b>${d.script?'有':'<span class=miss>缺</span>'}</b></div>`;
  h+=`<div>brief.json <b>${d.brief?'有':'<span class=miss>缺</span>'}</b></div>`;
  if(p.shots) h+=`<div>镜数 <b>${p.shots}</b></div><div>时长 <b>${p.duration} s</b></div>`;
  if(p.subs_lines) h+=`<div>字幕条数 <b>${p.subs_lines}</b></div>`;
  if(p.character_name) h+=`<div>主角 <b>${esc(p.character_name)}</b></div>`;
  h+='</div>';
  if(d.acts && d.acts.length) h+='<p class="lead" style="margin-top:12px">幕结构</p><div class="kv">'+
    d.acts.map(a=>`<div>${esc(a)}</div>`).join('')+'</div>';
  if(d.conflicts && d.conflicts.length){
    h+='<p class="lead" style="margin-top:12px">矛盾清单（'+d.conflicts.length+' 条）</p><ul class="issues">'+
      d.conflicts.map(c=>`<li>${esc(c)}</li>`).join('')+'</ul>';
  }
  if(d.text) h+=`<details><summary>展开完整剧本 v2（${d.chars} 字符）</summary><pre>${esc(d.text)}</pre></details>`;
  return h;
}
function g2(p){
  const d=p.G2;
  if(!d.have) return '<p class="empty">还没生成角色图。gen_character.py 出三视图 → 表情图 → 单角色参考图。</p>';
  const caps={turnaround:'三视图',expressions:'九宫格表情',ref:'单角色参考图'};
  let h=`<div class="kv"><div>已出 <b>${d.have}/3</b> 张</div></div><div class="row">`;
  h+=d.files.map(f=>`<figure><img loading="lazy" src="${f}"><figcaption>${caps[f.split('/').pop().replace('.png','')]||''}</figcaption></figure>`).join('');
  return h+'</div>';
}
function g3(p){
  const d=p.G3;
  if(!d.have) return '<p class="empty">还没出分镜图。gen_storyboard.py 逐镜出图，再 make_sheet.py 拼板、qa_storyboard.py 体检。</p>';
  let h=`<div class="kv"><div>分镜图 <b>${d.have}/${d.total}</b></div>`;
  if(d.qa){
    const q=d.qa;
    h+=`<div>逐镜体检 <b>${q.pass}/${d.total}</b> 通过</div>`;
    if(q.fail) h+=`<div>不合格 <b class="miss">${q.fail}</b></div>`;
    if(q.accepted && q.accepted.length) h+=`<div>已接受 <b class="warn">${q.accepted.length}</b></div>`;
    if(q.unknown) h+=`<div>未判定 <b class="warn">${q.unknown}</b></div>`;
  } else h+='<div>逐镜体检 <b class="miss">未做</b></div>';
  h+='</div>';
  if(d.qa && d.qa.issues){
    const ks=Object.keys(d.qa.issues);
    if(ks.length){
      h+='<ul class="issues">'+ks.map(k=>{
        const it=d.qa.issues[k];
        return `<li><span class="who ${it.accepted?'acc':''}">${k}${it.accepted?'（已接受）':''}</span> ${esc((it.issues||[]).join('；'))}</li>`;
      }).join('')+'</ul>';
    }
  }
  if(d.sheet) h+=`<div class="wide"><img loading="lazy" src="${d.sheet}"></div>`;
  return h;
}
function g4(p){
  const d=p.G4;
  if(!d.have) return `<p class="empty">还没生成视频片段（0/${d.total}）。gen_clips.py --group i/3 分组并行，只开 2–3 路。</p>`;
  let h=`<div class="kv"><div>片段 <b>${d.have}/${d.total}</b></div><div>体积 <b>${mb(d.bytes)}</b></div></div>`;
  if(d.missing && d.missing.length)
    h+=`<p class="miss">缺 ${d.missing.length} 段：${esc(d.missing.join(', '))}</p>`;
  else h+='<p class="ok">片段齐了。</p>';
  if(d.review) h+=`<div class="wide"><img loading="lazy" src="${d.review}"></div>`;
  return h;
}
function g5(p){
  const d=p.G5;
  const any=d.subs||d.voice||d.music||d.parts||d.mp4;
  if(!any) return '<p class="empty">还没做字幕/配音/合成。</p>';
  let h='<div class="kv">';
  h+=`<div>字幕 PNG <b>${d.subs}/${d.total}</b></div><div>软字幕 ass <b>${d.ass?'有':'无'}</b></div>`;
  h+=`<div>配音 wav <b>${d.voice}/${d.total}</b></div><div>配乐 bgm <b>${d.music?'有':'无'}</b></div>`;
  h+=`<div>拼接片段 <b>${d.parts}</b></div>`;
  if(d.duration) h+=`<div>成片时长 <b>${d.duration} s</b></div>`;
  h+='</div>';
  if(d.mp4) h+=`<div class="kv" style="margin-top:6px"><div>movie.mp4 <b>${mb(d.mp4)}</b></div><div>movie.mkv <b>${mb(d.mkv)||'无'}</b></div></div>`;
  if(d.mp4) h+=`<video controls preload="metadata" src="${TMPP}/${p.key}/final/movie.mp4"></video>`;
  if(p.cuts && (p.cuts.fixed.length || p.cuts.residual.length)){
    const c=p.cuts;
    h+=`<p class="lead" style="margin-top:14px">配音顺延 ${c.shifted} 句（最大 ${c.max_shift} s）· 变速 ${c.sped} 句（最大 ${c.max_tempo}×）· 修好 ${c.fixed.length} 句${c.residual.length?` · <b class="miss">残留 ${c.residual.length} 句</b>`:''}</p>
      <ul class="issues">`+c.fixed.map(x=>
        `<li><span class="who">${esc(x.shot)}</span> 旧版在 ${x.was_at}s 切掉 <b>${x.was_cut}</b>s → 现在 ${x.start}–${x.end}s 念完（顺延 ${x.shift}s${x.tempo>1.001?` · ${x.tempo}×`:''}）</li>`).join('')
      +c.residual.map(x=>
        `<li class="res"><span class="who">${esc(x.shot)}</span> 仍超出片尾 <b>${x.missing}</b>s（起播 ${x.start}s）</li>`).join('')+'</ul>';
  }
  return h;
}
function renderOverview(){
  document.querySelectorAll('.item').forEach(el=>el.classList.remove('on'));
  const ov = document.getElementById('ov-item');
  if(ov) ov.classList.add('on');
  const ci = document.getElementById('cut-item');
  if(ci) ci.classList.remove('on');
  // 按页码顺序（P001 → P102），只放 mp4；preload=metadata 让卡片直接显示成片首帧，点播放才拉全片
  const vs = DATA.projects.filter(p=>p.video).sort((a,b)=>a.num-b.num);
  const _s = localStorage.getItem('vcols')||'';
  const saved = ['3','4','5','6'].includes(_s) ? _s : '';
  const cards = vs.map(p=>{
    const v=p.video, g=p.G5||{};
    const tags = p.tags||'';
    const tagsRow = tags
      ? `<div class="vtagrow"><span class="vtags">${esc(tags)}</span>
           <button class="copybtn" data-tags="${esc(tags)}" onclick="copyTags(this)">复制</button></div>`
      : '';
    return `<div class="vcard">
      <div class="vt"><span class="pk">${esc(p.key.replace('page','P'))}</span><span class="tt">${esc(p.title)}</span></div>
      <div class="vm">${g.duration?g.duration+' s · ':''}mp4 ${mb(v.size)}</div>
      <video controls preload="metadata" playsinline src="${v.src}"
             onclick="if(this.paused)this.play()"></video>
      ${tagsRow}
    </div>`;
  }).join('');
  const cols = ['auto','3','4','5','6'].map(c=>{
    const on = (saved ? saved===c : c==='auto') ? ' on' : '';
    return `<button class="${on.trim()}" onclick="setCols('${c}')">${c==='auto'?'自动':c}</button>`;
  }).join('');
  document.getElementById('detail').innerHTML = `
    <div class="head"><div><h2>总览 · 全部成片</h2>
      <div class="meta">共 <b>${vs.length}</b> 部 · 按页码顺序（P001 → P102）· 点击播放</div></div>
      <div class="colpick">每行${cols}</div></div>
    <div class="vgrid"${saved?` style="--vcols:${saved}"`:''}>${cards||'<p class="empty">还没有成片。</p>'}</div>`;
  location.hash = '__overview__';
}
function setCols(n){
  if(n==='auto') localStorage.removeItem('vcols'); else localStorage.setItem('vcols', n);
  renderOverview();
}
function seekTo(id,t){
  const v=document.getElementById(id);
  if(!v) return;
  v.currentTime=t;
  v.play();
}
function renderCuts(){
  document.querySelectorAll('.item').forEach(el=>el.classList.remove('on'));
  const ci=document.getElementById('cut-item');
  if(ci) ci.classList.add('on');
  const ov=document.getElementById('ov-item');
  if(ov) ov.classList.remove('on');
  const vs=DATA.projects.filter(p=>p.cuts && (p.cuts.fixed.length||p.cuts.residual.length)).sort((a,b)=>a.num-b.num);
  const nFixed=vs.reduce((s,p)=>s+p.cuts.fixed.length,0);
  const nRes=vs.reduce((s,p)=>s+p.cuts.residual.length,0);
  const cards=vs.map(p=>{
    const c=p.cuts, vid='cv-'+p.key;
    const rows=c.stale ? c.fixed.map(x=>
      `<li><b>${esc(x.shot)}</b> 旧版在 ${x.was_at}s 切掉 <b class="miss">${x.was_cut} s</b>（按顺延算可念完，成片待重合成）</li>`).join('')
    : c.fixed.map(x=>{
      const t=Math.max(0,x.start-0.8);
      return `<li><b>${esc(x.shot)}</b> 旧版在 ${x.was_at}s 切掉 <b class="miss">${x.was_cut} s</b>
        → 现在 ${x.start}–${x.end}s 念完（顺延 ${x.shift}s${x.tempo>1.001?` · ${x.tempo}×`:''}）
        <button class="cutbtn" onclick="seekTo('${vid}',${t.toFixed(2)})">从这里听</button></li>`;
    }).join('');
    const rrows=c.residual.map(x=>
      `<li class="res"><b>${esc(x.shot)}</b> 仍超出片尾 <b class="miss">${x.missing} s</b>（起播 ${x.start}s）</li>`).join('');
    return `<div class="vcard">
      <div class="vt"><span class="pk">${esc(p.key.replace('page','P'))}</span>${esc(p.title)}</div>
      <div class="vm">成片 ${c.duration||'?'} s · 顺延 ${c.shifted} 句（最大 ${c.max_shift} s）· 变速 ${c.sped} 句（最大 ${c.max_tempo}×）· 修好 ${c.fixed.length} 句${c.residual.length?` · 残留 ${c.residual.length} 句`:''}${c.stale?' · <b class="miss">成片未按顺延重合成</b>':''}</div>
      <video id="${vid}" controls preload="metadata" playsinline src="${TMPP}/${p.key}/final/movie.mp4"></video>
      <ul class="cutlist">${rows}${rrows}</ul>
    </div>`;
  }).join('');
  document.getElementById('detail').innerHTML=`
    <div class="head"><div><h2>配音顺延 · 试听</h2>
      <div class="meta">共 <b>${vs.length}</b> 页 · 修好 <b>${nFixed}</b> 句（旧版会被切、现在顺延念完）
        · 残留 <b>${nRes}</b> 句 · 点「从这里听」跳到这句在新版里的起播点（提前 0.8s 起播）
        · 完整清单见 <code><分类>/work/_audit/voice_issues.md</code></div></div></div>
    <div class="vgrid">${cards||'<p class="empty">没有发现配音截断。</p>'}</div>`;
  location.hash='__cuts__';
}
function select(key){
  if(key==='__cuts__'){
    if(view!=='cuts'){ view='cuts'; renderCuts(); }
    return;
  }
  if(key==='__overview__'){
    if(view!=='ov'){ view='ov'; renderOverview(); }
    return;
  }
  const p = DATA.projects.find(x=>x.key===key);
  if(!p) return;
  view='page';
  const ov = document.getElementById('ov-item');
  if(ov) ov.classList.remove('on');
  const ci = document.getElementById('cut-item');
  if(ci) ci.classList.remove('on');
  goPageOf(key);
  document.querySelectorAll('.item').forEach(el=>el.classList.toggle('on', el.dataset.k===key));
  const parts = ['G1','G2','G3','G4','G5'].map(g=>{
    const done=p.done[g], part=partial(p,g);
    return `<div class="card"><h3>${g} · ${GN[g]} <span class="tag ${done?'done':(part?'part':'')}">${done?'完成':(part?'进行中':'未开始')}</span></h3>${window['g'+g[1]](p)}</div>`;
  }).join('');
  const shot = p.poster || p.src;
  document.getElementById('detail').innerHTML = `
    <div class="head">
      ${shot?`<img src="${shot}">`:''}
      <div><h2>${esc(p.title)}</h2>
        <div class="meta">${esc(p.key)} · ${esc([p.cat,p.sub].filter(Boolean).join('·'))}${p.cat?' · ':''}${esc(p.cn_animal)}${p.en_animal?' / '+esc(p.en_animal):''} ·
          镜数 <b>${p.shots||'—'}</b> · 时长 <b>${p.duration||'—'}${p.duration?' s':''}</b>${p.started?'':' · <b>未开工</b>（预览为 PDF 原始思维导图页 p'+String(p.num).padStart(3,'0')+'）'}</div>
        <div class="chips">${['G1','G2','G3','G4','G5'].map(g=>
          `<span class="chip ${p.done[g]?'done':(partial(p,g)?'part':'')}">${g} ${p.done[g]?'完成':(partial(p,g)?'进行中':'未开始')}</span>`).join('')}</div>
        ${p.group&&p.group.id?`<div class="gline">同组（必须一起考虑，排产相邻）：${esc(p.group.name)} · ${p.group.others.join(' / ')}<span class="gnote">${esc(p.group.note)}</span></div>`:''}
      </div></div>${parts}`;
  location.hash = key;
}
renderPager();
renderList();
document.getElementById('ov-item').onclick = ()=>select('__overview__');
document.getElementById('cut-item').onclick = ()=>select('__cuts__');
const _h = location.hash.slice(1);
const first = _h || (DATA.projects.find(p=>!p.done.G5)||DATA.projects[0]).key;
select(first);
window.addEventListener('hashchange', ()=>{ const k = location.hash.slice(1); if(k) select(k); });
"""


def build_html(root: Path, projects: list[dict], title: str, per_page: int = 20) -> str:
    done_count = {g: sum(1 for p in projects if p["done"][g]) for g in GROUPS}
    started = sum(1 for p in projects if p.get("started"))
    payload = {"generated": time.strftime("%Y-%m-%d %H:%M"), "projects": projects,
               "tmpPrefix": TMP_PREFIX, "workPrefix": WORK_PREFIX}
    summary = f"已开工 {started}/{len(projects)} · " + " · ".join(f"{g} {done_count[g]}/{len(projects)}" for g in GROUPS)
    pages_total = max(1, -(-len(projects) // per_page))
    n_video = sum(1 for p in projects if p.get("video"))
    n_cut_pages = sum(1 for p in projects
                      if (p.get("cuts") or {}).get("fixed") or (p.get("cuts") or {}).get("residual"))
    n_cuts = sum(len((p.get("cuts") or {}).get("fixed", [])) for p in projects)
    n_res = sum(len((p.get("cuts") or {}).get("residual", [])) for p in projects)
    js = JS.replace('__DATA__', json.dumps(payload, ensure_ascii=False)).replace('__PER__', str(per_page))
    return f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body>
<div class="wrap">
<aside>
  <h1>{html.escape(title)}</h1>
  <div class="sub">共 {len(projects)} 个项目 · 每页 {per_page} 个（{pages_total} 页）· 生成于 {payload['generated']}</div>
  <div class="summary">{summary}</div>
  <div class="ovitem" id="ov-item" title="全部成片，按页码顺序，点开即播">
    <span class="n">总览 · 全部成片</span><span class="c">{n_video} 部</span>
  </div>
  <div class="ovitem" id="cut-item" title="配音顺延后念完整的句子（旧版会被硬切），可定位试听">
    <span class="n">配音顺延 · 试听</span><span class="c">{n_cut_pages} 页 / 修好 {n_cuts} 句{f' · 残留 {n_res}' if n_res else ''}</span>
  </div>
  <div id="list"></div>
  <div class="pager" id="pager"></div>
</aside>
<main><div id="detail"></div></main>
</div>
<script>{js}</script>
</body></html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="分类的 work 根（入库件）")
    ap.add_argument("--tmp", default="", help="产物根目录（缺省 <root>/../tmp）")
    ap.add_argument("--out", default="", help="输出 HTML，缺省 <分类>/index.html（分类根，与 work/ tmp/ 同级）")
    ap.add_argument("--title", default="英语启蒙视频 · 进度看板")
    ap.add_argument("--per-page", type=int, default=20, help="左侧项目列表每页条数（分页）")
    args = ap.parse_args()

    root = Path(args.root)
    if not root.is_dir():
        raise SystemExit(f"{root} 不是目录")
    tmp = _paths.tmp_root(root, args.tmp)
    out = Path(args.out) if args.out else root.parent / "index.html"
    set_prefixes(root, tmp, out)   # 前缀要在 collect() 之前算好，页面里的路径才带上正确前缀
    projects = collect(root, tmp, page_topics(root), load_tags(root))
    if not projects:
        raise SystemExit(f"{root} 下没有 page* 目录")

    per_page = max(1, args.per_page)
    out.write_text(build_html(root, projects, args.title, per_page), encoding="utf-8")

    done_count = {g: sum(1 for p in projects if p["done"][g]) for g in GROUPS}
    print(f"已写入 {out}（{len(projects)} 个项目，每页 {per_page} 个）")
    print("  完成度：" + "  ".join(f"{g} {done_count[g]}/{len(projects)}" for g in GROUPS))
    started = [p["key"] for p in projects if any(p["done"].values())]
    print(f"  已开工：{len(started)} 个（{', '.join(started[:12])}{' …' if len(started) > 12 else ''}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())