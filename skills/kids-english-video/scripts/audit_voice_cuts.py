#!/usr/bin/env python3
"""配音排布审计：报告每页「顺延 / 变速 / 仍被切」的情况，给看板当数据源。

背景：`build_video.py` 默认 `--voice flow` —— 每句配音从「镜起点 +0.30s」起播，
若上一句还没说完就顺延到后面镜头的空白里（不再把句尾硬切）；顺延漂太多时给长句轻微变速
（上限 `VOICE_TEMPO_MAX`）。旧行为 `--voice cut` 是在镜尾 `atrim` 硬切。

本脚本对每页算两份账：
  fixed    旧行为下**会被切掉句尾**、现在顺延/变速后念完整了的句子（附旧切断点、新起播时刻）
  residual 顺延之后仍超出片尾、还是会被切掉的句子（正常应为空）

时间轴与排布**直接复用 build_video 的 compute_lengths / voice_plan**，不另写公式。
产物 `<分类>/work/_audit/voice_cuts.json` 由看板 `make_progress.py` 读取。

用法:
    python3 audit_voice_cuts.py --root <分类>/work --print
    python3 audit_voice_cuts.py --root <分类>/work --tempo-max 1.0   # 按「不变速」口径审计
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _paths  # noqa: E402
import build_video as bv  # noqa: E402


def audit_page(project: Path, tmp: Path, tempo_max: float) -> dict | None:
    """project = work 根下的页目录（brief.json 在这）；产物在 tmp 根的同名页目录下。"""
    brief_path = project / "brief.json"
    if not brief_path.is_file():
        return None
    brief = json.loads(brief_path.read_text(encoding="utf-8"))
    shots = brief.get("shots") or []
    prod = tmp / project.name
    clips, voice = prod / "clips", prod / "voice"
    if not shots or not all((clips / f"{s['id']}.mp4").is_file() for s in shots):
        return None
    lengths = bv.compute_lengths(shots, clips, voice)
    total = sum(lengths.values())
    plan, _ = bv.voice_plan(shots, lengths, voice, tempo_max=tempo_max)

    fixed, residual = [], []
    for item in plan:
        sid = item["shot"]
        # 旧行为（镜尾硬切）下这句会被切掉多少
        was_cut = bv.wav_duration(voice / f"{sid}.wav") + bv.LEAD_SILENCE - item["shot_len"]
        end = item["start"] + item["dur"]
        rec = {
            "shot": sid,
            "was_at": round(item["shot_start"] + item["shot_len"], 2),
            "was_cut": round(max(0.0, was_cut), 2),
            "start": round(item["start"], 2),
            "end": round(end, 2),
            "shift": round(item["shift"], 2),
            "tempo": round(item["tempo"], 2),
        }
        if end > total + 0.01:
            rec["missing"] = round(end - total, 2)
            residual.append(rec)
        elif was_cut > 0.15:
            fixed.append(rec)

    mp4 = prod / "final" / "movie.mp4"
    marker = prod / "final" / "voice_mode.txt"
    on_disk = marker.read_text(encoding="utf-8").strip() if marker.is_file() else ""
    return {
        "duration": round(bv.probe_duration(mp4), 2) if mp4.is_file() else None,
        # 成片在盘上是不是按顺延（flow）合成的；没标记的页只要 fixed/residual 都空就不算过期
        "on_disk": on_disk or "unknown",
        "stale": on_disk != "flow" and bool(fixed or residual),
        "n_voice": len(plan),
        "shifted": sum(1 for p in plan if p["shift"] > 0.01),
        "max_shift": round(max((p["shift"] for p in plan), default=0.0), 2),
        "sped": sum(1 for p in plan if p["tempo"] > 1.001),
        "max_tempo": round(max((p["tempo"] for p in plan), default=1.0), 2),
        "fixed": fixed,
        "residual": residual,
    }


def build_report(doc: dict) -> str:
    """把审计结果写成一份人读的配音问题清单（Markdown）。"""
    pages = doc["pages"]
    fixed_pages = {k: v for k, v in pages.items() if v["fixed"]}
    res_pages = {k: v for k, v in pages.items() if v["residual"]}
    done = {k: v for k, v in fixed_pages.items() if not v["stale"]}
    pending = {k: v for k, v in fixed_pages.items() if v["stale"]}
    drift_big = {k: v for k, v in pages.items()
                 if not v["residual"] and v["max_shift"] > 1.2}

    def row(k: str, v: dict) -> str:
        return (f"| {k.replace('page', 'P')} | {v['duration'] or '?'} | {v['shifted']} | "
                f"{v['max_shift']} | {v['sped']} | {v['max_tempo']} | {len(v['fixed'])} | "
                f"{len(v['residual'])} | {'待重合成' if v['stale'] else '已重合成'} |")

    head = ("| 页 | 成片 s | 顺延句 | 最大漂移 s | 变速句 | 最大倍速 | 修好句 | 残留句 | 成片状态 |\n"
            "|---|---|---|---|---|---|---|---|---|")
    L = [
        "# 配音问题清单（儿童英语启蒙视频系列）",
        "",
        f"生成于 {doc['generated']} · 由 `skills/kids-english-video/scripts/audit_voice_cuts.py` "
        "自动生成，**不要手改**（改完跑一次 `--report` 覆盖）。",
        "",
        "## 口径（build_video 的时间轴）",
        "",
        f"- 每句配音从「本镜起点 + {doc['lead_silence']}s」起播；**上一句没说完就顺延到后面镜头**，"
        f"不在镜尾硬切（句间至少留 {doc['gap']}s）。",
        f"- 顺延会让声音相对画面往后漂；漂移超过 {doc['drift_budget']}s 时给长句**轻微变速**"
        f"（上限 {doc['tempo_max']}×，原配音本身 0.90 倍速，1.25× ≈ 正常语速的 1.125 倍）。",
        "- **残留截断** = 顺延 + 变速之后仍超出片尾、还是会被切掉的句子（正常应为 0）。",
        f"- **字幕跟着配音走**（build_video 的 `sub_windows`）：字幕窗口 = 整镜窗口整体后移"
        f"「顺延量」，右端再伸到配音念完（配音越过镜尾继续念时）；若挪过去撞上下一句字幕，"
        f"就在下一句字幕开头停住。没顺延、也没越过镜尾的句子，字幕窗口与原来逐帧一致。"
        f"清单见 `<分类>/work/_audit/subtitle_sync.md`（跑 `report_subtitle_sync.py` 覆盖）。",
        "",
        "## 一、已修好（声音念完整，成片已按顺延重合成）",
        "",
        head,
    ]
    for k, v in sorted(done.items()):
        L.append(row(k, v))
    if not done:
        L.append("| — | — | — | — | — | — | — | — | — |")

    L += ["", "## 二、还没处理完（需要决策或补跑）", ""]
    if pending:
        L += ["### 2.1 计划已算好、成片还没重合成", "", head]
        for k, v in sorted(pending.items()):
            L.append(row(k, v))
        L.append("")
    for k, v in sorted(res_pages.items()):
        L += [f"### {k.replace('page', 'P')} —— 顺延 + 变速后**仍有 {len(v['residual'])} 句被片尾切掉**", "",
              "| 句 | 旧版切断点 s | 旧版缺 s | 现在起播 s | 念到 s | 顺延 s | 倍速 | 仍缺 s |",
              "|---|---|---|---|---|---|---|---|"]
        for c in v["fixed"] + v["residual"]:
            L.append(f"| {c['shot']} | {c['was_at']} | {c['was_cut']} | {c['start']} | {c['end']} | "
                     f"{c['shift']} | {c['tempo']} | {c.get('missing', '')} |")
        L.append("")
    if drift_big:
        L += ["### 2.2 声音放得下、但相对画面往后漂得较多（≥1.2s）", "",
              "漂移不会切掉任何字，只是这句念的时候画面已经走到后面镜头了。", "", head]
        for k, v in sorted(drift_big.items()):
            L.append(row(k, v))
        L.append("")

    L += ["## 三、工具（复现 / 再修）", "",
          "- 重合成某页（只换音轨，画面字幕不动）："
          "`../_env/.venv/bin/python kid-english/skills/kids-english-video/scripts/build_video.py "
          "--brief <分类>/work/pageNNN/brief.json --project <分类>/work/pageNNN`",
          "- 复现旧行为（镜尾硬切）：同一条命令加 `--voice cut`；"
          "关掉变速：加 `--voice-tempo-max 1.0`；放宽变速上限：`--voice-tempo-max 1.4`",
          "- 重算清单：`../_env/.venv/bin/python kid-english/skills/kids-english-video/scripts/audit_voice_cuts.py "
          "--root <分类>/work --report <分类>/work/_audit/voice_issues.md`",
          "- 看板对应视图：「配音顺延 · 试听」（`<分类>/work/index.html`）。",
          ""]
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="分类的 work 根（入库件）")
    ap.add_argument("--tmp", default="", help="产物根目录（缺省 <root>/../tmp）")
    ap.add_argument("--out", default="", help="输出 JSON，缺省 <root>/_audit/voice_cuts.json")
    ap.add_argument("--tempo-max", type=float, default=bv.VOICE_TEMPO_MAX,
                    help=f"排布允许的最大变速（1.0 = 不变速，默认 {bv.VOICE_TEMPO_MAX}）")
    ap.add_argument("--print", dest="show", action="store_true", help="同时打印明细")
    ap.add_argument("--report", default="", help="另外写一份人读的 Markdown 清单（如 <分类>/work/_audit/voice_issues.md）")
    args = ap.parse_args()

    root = Path(args.root)
    tmp = _paths.tmp_root(root, args.tmp)
    pages: dict[str, dict] = {}
    for project in sorted(p for p in root.glob("page*") if p.is_dir()):
        info = audit_page(project, tmp, args.tempo_max)
        if info is not None:
            pages[project.name] = info

    out = Path(args.out) if args.out else root / "_audit" / "voice_cuts.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = {
        "generated": time.strftime("%Y-%m-%d %H:%M"),
        "mode": "flow" if args.tempo_max > 1.0 else "flow-no-tempo",
        "lead_silence": bv.LEAD_SILENCE, "gap": bv.VOICE_GAP,
        "drift_budget": bv.VOICE_DRIFT, "tempo_max": args.tempo_max,
        "pages": pages,
    }
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")

    hit = {k: v for k, v in pages.items() if v["fixed"] or v["residual"]}
    n_fixed = sum(len(v["fixed"]) for v in pages.values())
    n_res = sum(len(v["residual"]) for v in pages.values())
    stale = [k for k, v in pages.items() if v["stale"]]
    print(f"已写入 {out}")
    if args.report:
        rp = Path(args.report)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(build_report(doc), encoding="utf-8")
        print(f"已写入 {rp}")
    print(f"  扫描 {len(pages)} 页 · 修好 {n_fixed} 句（{len(hit)} 页）· 仍被切 {n_res} 句")
    if stale:
        print(f"  待重合成（盘上还是旧硬切版）：{'、'.join(sorted(stale))}")
    if args.show:
        for key, v in sorted(hit.items()):
            flag = " [未重合成]" if v["stale"] else ""
            print(f"  {key} 成片 {v['duration']}s{flag} · 顺延 {v['shifted']} 句（最大 {v['max_shift']}s）"
                  f" · 变速 {v['sped']} 句（最大 {v['max_tempo']}×）"
                  f" · 修好 {len(v['fixed'])} 句 · 残留 {len(v['residual'])} 句")
            for c in v["fixed"]:
                speed = f"，{c['tempo']}×" if c["tempo"] > 1.001 else ""
                print(f"    修好 {c['shot']}：旧版在 {c['was_at']}s 切掉 {c['was_cut']}s → "
                      f"现在 {c['start']}–{c['end']}s 念完（顺延 {c['shift']}s{speed}）")
            for c in v["residual"]:
                print(f"    残留 {c['shot']}：仍超出片尾 {c['missing']}s（起播 {c['start']}s）")
    return 0


if __name__ == "__main__":
    sys.exit(main())