#!/usr/bin/env python3
"""阶段 4：按剧本简报逐镜生成分镜首帧图。

用法:
    python3 gen_storyboard.py --brief <W>/brief.json --ref <W>/character/ref.png \
        --out <T>/storyboard              # <W> = work/pageNNN，<T> = tmp/pageNNN
    （产物在 tmp 根下，--ref 必须显式传：缺省 <out>/../character/ref.png 会指到 tmp 里）
    python3 gen_storyboard.py --brief shots.json --out ... --only shot07,shot12 --force
    python3 gen_storyboard.py --brief shots.json --out ... --jobs 3     # 并发 3（网关会排队，别开太多）

参考图分两类（车辆页要给「小男孩 + 车定妆图」）：
    `character_refs`（或 `--ref a.png`，逗号分隔可多张）只在 `guard=true` 的镜挂；
    `refs` 每镜都挂（页面固定物件，如车/道具，空镜也要）。两者都缺省时取 `<out>/../character/ref.png`。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api  # noqa: E402

GUARD = ("EXACTLY ONE character in the entire frame. No second copy of the character, no other "
         "animals, no humans.")

# 景别词表：scene 里写明的机位/景别，抽出来提到 prompt 前部当硬指令。
# 埋在长句中间的 "Close-up of ..." 生图模型经常当耳旁风，照样画全身中景
# （见 references/pitfalls.md #23）。长词排前面，避免 "EXTREME MACRO CLOSE-UP" 只匹配到 "CLOSE-UP"。
_FRAMING_RE = re.compile(
    r"(?:EXTREME\s+MACRO(?:\s+CLOSE-?UP)?"
    r"|EXTREME\s+CLOSE-?UP"
    r"|MACRO(?:\s+SHOT)?"
    r"|CLOSE-?UP"
    r"|CLOSE\s+SHOT"
    r"|MEDIUM-WIDE(?:\s+SHOT)?"
    r"|MEDIUM\s+CLOSE(?:\s+SHOT)?"
    r"|MEDIUM(?:\s+EYE-LEVEL)?\s+SHOT"
    r"|WIDE\s+(?:LANDSCAPE\s+|SIDE\s+|GOLDEN-HOUR\s+|SUMMER\s+)?SHOT"
    r"|FULL-?BODY(?:\s+SIDE\s+VIEW)?"
    r"|(?:SIDE|FRONT\s+THREE-QUARTER|THREE-QUARTER|BEHIND-SIDE|TOP-DOWN)\s+(?:VIEW|SHOT)"
    r"|(?:LOW|HIGH)[- ]ANGLE(?:\s+(?:MACRO|CLOSE-?UP|SHOT))?"
    r"|(?:OVERHEAD|BIRD'?S[- ]EYE|ESTABLISHING|UNDERWATER|WATER-LEVEL|GROUND-LEVEL|EYE-LEVEL)\s+"
    r"(?:MACRO\s+|CLOSE\s+|SIDE\s+)?SHOT)", re.IGNORECASE)
# "只拍局部"的信号：命中就要在 prompt 里明说画面外不许出现身体其余部分。
_TIGHT_RE = re.compile(
    r"MACRO|EXTREME\s+CLOSE-?UP|fills\s+the\s+(?:centre|center|frame)|"
    r"only\s+the\s+[a-z\- ]{0,30}(?:beak|snout|feet|legs|tail|wing)|"
    r"\bLEGS\s+ONLY\b|\bBEAK\s+ONLY\b|no\s+head|no\s+eyes|no\s+full\s+body|"
    r"out\s+of\s+frame|large\s+in\s+the\s+(?:centre|center)", re.IGNORECASE)
# 朝向：只认 "facing / faces / turned to / running towards" 这类明确说法，
# 不认 "the tail points towards the LEFT"（那是尾巴，不是脸）。
_DIR_RE = re.compile(
    r"\b(?:FAC(?:ING|ES)|TURN(?:ED|S|ING)?\s+TO|RUN(?:NING|S)?\s+TOWARDS?)\s+"
    r"(?:THE\s+)?(LEFT|RIGHT)\b", re.IGNORECASE)
_DIR_SAFE_RE = re.compile(r"\bFAC(?:ING|ES)\b", re.IGNORECASE)


def framing_clause(scene: str, guard: bool = True) -> str:
    """从 scene 抽出景别/朝向，拼成前置硬指令；抽不到就返回空串。

    guard=False 是空镜（画面里不该出现角色）：只保留景别短语本身，
    另外两句（"角色占满画面" / "角色朝向"）一律不加——它们都在讲角色，
    空镜里会凭空把"角色"这个概念喂给模型，正是"蛋壳微距里冒出一只毛毛虫"
    这类空镜穿帮的来源（见 references/pitfalls.md）。
    """
    parts: list[str] = []
    m = _FRAMING_RE.search(scene)
    if m:
        phrase = re.sub(r"\s+", " ", m.group(0)).upper()
        clause = f"FRAMING — follow exactly: {phrase}."
        if guard:
            if _TIGHT_RE.search(scene):
                clause += (" Only the named body part is inside the frame; the rest of the character "
                           "(head, eyes, body, wings, legs, tail) is OUT of frame and must not appear.")
            elif "CLOSE" in phrase:
                clause += " The character fills most of the frame; do not pull back to a full-body shot."
        parts.append(clause)
    if guard:
        d = _DIR_RE.search(scene)
        if d and _DIR_SAFE_RE.search(scene):
            parts.append(f"SCREEN DIRECTION — the character faces the {d.group(1).upper()} side of the "
                         "frame; head, beak/snout and body all point that way.")
    return " ".join(parts)


def build_prompt(style: str, character: str, shot: dict) -> str:
    """按 shot['guard'] 组装 prompt。

    guard 缺省为 true：加唯一性护栏 + 角色块（防模型复制出多只角色）。
    guard=false：本镜是"空镜"（道具/环境特写，画面上不应出现角色，如"蛋出现裂缝"）。
    此时**必须同时去掉护栏与角色块**——护栏会反过来把角色强塞进画面。
    两者都带上 framing_clause 的景别短语：景别是硬指令，必须压在 scene 前面；
    但 guard=false 时 framing_clause 不再输出任何含 "character" 的句子（见其 docstring）。
    """
    guard = bool(shot.get("guard", True))
    framing = framing_clause(shot["scene"], guard)
    if guard:
        return f"{style} {GUARD} {framing} {character} {shot['scene']}"
    return f"{style} {framing} {shot['scene']}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", default="",
                    help="参考图，逗号分隔可给多张（如「小男孩, 车」）；缺省时读 brief 顶层 refs，"
                         "再缺省取 <out>/../character/ref.png")
    ap.add_argument("--only", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--tier", default="standard")
    ap.add_argument("--jobs", type=int, default=1, help="并发度，建议 2–3")
    args = ap.parse_args()

    brief = api.load_brief(args.brief)
    style, character = brief.get("style", ""), brief.get("character", "")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    # 参考图分两类（相对路径按 brief.json 所在目录解析）：
    #   character_refs —— 只在 guard=true 的镜挂（空镜挂它会把主角"吸"回画面）
    #   refs           —— 每镜都挂：页面的固定物件（车辆/道具）定妆图，空镜也要，
    #                     否则"车在每镜各长一副样子"（见 references/pitfalls.md #43）
    # --ref（逗号分隔）优先级最高，等价于给 character_refs。
    brief_dir = Path(args.brief).parent

    def resolve_many(paths: list) -> list[Path]:
        resolved = [Path(p) if Path(p).is_absolute() else brief_dir / p for p in paths]
        missing = [p for p in resolved if not p.is_file()]
        if missing:
            print(f"警告：未找到参考图 {', '.join(str(p) for p in missing)}")
        return [p for p in resolved if p.is_file()]

    if args.ref:
        character_refs = resolve_many([p.strip() for p in args.ref.split(",") if p.strip()])
    elif brief.get("character_refs"):
        character_refs = resolve_many(brief["character_refs"])
    else:
        character_refs = resolve_many([out.parent / "character" / "ref.png"])
    always_refs = resolve_many(brief.get("refs") or [])

    # 多形态角色（生命周期 / 换装）：brief 顶层 stages 里按形态给「角色描述 + 锚点」，
    # 单镜用 "stage": "<形态名>" 选用；解析不到的镜次回落缺省角色与 character_refs。
    stages = brief.get("stages") or {}

    def resolve_ref(path_str: str) -> list[Path] | None:
        p = Path(path_str)
        if not p.is_absolute():
            p = brief_dir / p
        if not p.is_file():
            print(f"警告：形态锚点不存在 {p}，回落缺省参考图")
            return character_refs
        return [p]

    only = {s.strip() for s in args.only.split(",") if s.strip()}
    pending: list[tuple[str, str, Path, bool, list[Path], list[Path]]] = []
    for shot in brief["shots"]:
        sid = shot["id"]
        if only and sid not in only:
            continue
        target = out / f"{sid}.png"
        if target.is_file() and not args.force:
            print(f"跳过 {sid}")
            continue
        guard = bool(shot.get("guard", True))
        stage = stages.get(shot.get("stage") or "") or {}
        char = stage.get("character") or shot.get("character") or character
        shot_char_refs = resolve_ref(stage["ref"]) if stage.get("ref") else character_refs
        pending.append((sid, build_prompt(style, char, shot), target, guard,
                        shot_char_refs, always_refs))

    def render(item: tuple[str, str, Path, bool, list[Path], list[Path]]) -> None:
        sid, prompt, target, guard, shot_char_refs, always = item
        # 空镜（guard=false）去掉主角参考图：参考图会把主角"吸"回画面。
        # 页面固定物件（车/道具）的参考图照挂 —— 空镜里出现的往往正是它。
        shot_refs = ((shot_char_refs if guard else []) + always) or None
        print(f"[{sid}] 提交{'（空镜）' if not guard else ''}...", flush=True)
        if api.generate_image(prompt, target, tier=args.tier, refs=shot_refs):
            print(f"[{sid}] 已保存", flush=True)

    api.map_parallel(pending, render, args.jobs)

    print("DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())