#!/usr/bin/env python3
"""阶段 3：生成角色三视图、九宫格表情图、单角色参考图。

用法:
    python3 gen_character.py --brief shots.json --out <项目>/character
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api  # noqa: E402

TURNAROUND = (
    "PROFESSIONAL CHARACTER TURNAROUND SHEET. Show the SAME character in four full-body views standing "
    "side by side, all at exactly the same scale on one horizontal line, all facing the same way in a "
    "neutral standing pose: (1) front view, (2) three-quarter view, (3) side profile view, (4) back view. "
    "Clean character-model-sheet layout, thin light guide line under the feet, no perspective distortion. "
    "Cinematic 16:9 frame, no text, no labels, no watermark."
)

EXPRESSIONS = (
    "PROFESSIONAL EXPRESSION SHEET. A clean 3x3 grid of nine head-and-shoulders busts of the SAME "
    "character, identical scale and identical lighting in every cell, only the facial expression changes. "
    "The nine expressions, left to right, top to bottom: "
    "(1) happy and smiling with narrowed content eyes; "
    "(2) curious with wide-open sparkling eyes and head tilted; "
    "(3) surprised with pupils tiny and mouth open in a small O; "
    "(4) focused and about to pounce, pupils dilated, ears forward; "
    "(5) sad and disappointed, ears drooping, eyes looking down; "
    "(6) excited and joyful, mouth open in a happy grin; "
    "(7) sleepy with half-closed heavy eyelids and a small yawn; "
    "(8) proud and smug with chin up; "
    "(9) alert and startled, ears fully upright, eyes wide. "
    "Cinematic 16:9 frame, no text, no labels, no watermark."
)

REF = (
    "CHARACTER REFERENCE PORTRAIT. EXACTLY ONE character, full body, standing in a neutral pose, facing "
    "the camera three-quarter front. Plain flat light-grey studio background, soft even lighting, full "
    "body in frame, no text, no watermark."
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True, help="剧本简报 JSON（提供 style / character）")
    ap.add_argument("--out", required=True, help="产物目录（tmp 根下：三视图/表情）")
    ap.add_argument("--ref-out", default="",
                    help="ref.png 输出路径（入库件）；缺省 <out>/ref.png，"
                         "常规用法指 <分类>/work/pageNNN/character/ref.png")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--tier", default="standard")
    ap.add_argument("--character-text", default="",
                    help="覆盖 brief 里的 character 描述（多形态角色用：如生命周期里的蝌蚪/幼蛙锚点），"
                         "配合 --ref-out 写到 work/pageNNN/character/ref-<形态>.png")
    ap.add_argument("--ref-only", action="store_true",
                    help="只出单角色参考图，跳过三视图/表情图（补形态锚点时用）")
    args = ap.parse_args()

    brief = api.load_brief(args.brief)
    style, character = brief.get("style", ""), brief.get("character", "")
    if args.character_text:
        character = args.character_text
    if not style or not character:
        raise SystemExit("brief 中必须提供 style 与 character")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    turn = out / "turnaround.png"
    if not args.ref_only and (args.force or not turn.is_file()):
        print("[三视图] 生成中...", flush=True)
        if api.generate_image(f"{style} {character} {TURNAROUND}", turn, tier=args.tier):
            print(f"[三视图] {turn}", flush=True)

    expr = out / "expressions.png"
    if not args.ref_only and (args.force or not expr.is_file()):
        print("[表情图] 生成中...", flush=True)
        if api.generate_image(f"{style} {character} {EXPRESSIONS}", expr,
                              tier=args.tier, refs=[turn] if turn.is_file() else None):
            print(f"[表情图] {expr}", flush=True)

    # 单角色参考图：三视图里有多个视图，模型会照着复制，故单独出一张。
    # 它是入库件（G4 的身份锚点），默认写 <out>/ref.png，可用 --ref-out 指到 work 根下。
    ref = Path(args.ref_out) if args.ref_out else out / "ref.png"
    ref.parent.mkdir(parents=True, exist_ok=True)
    if args.force or not ref.is_file():
        print("[单角色参考图] 生成中...", flush=True)
        if api.generate_image(f"{style} {character} {REF}", ref, tier=args.tier):
            print(f"[单角色参考图] {ref}", flush=True)

    print("DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())