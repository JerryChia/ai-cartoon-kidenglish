#!/usr/bin/env python3
"""车辆页跨镜一致性体检（G3 出口判据之一，见 references/vehicle-pages.md）。

抽 6–7 镜（首镜 + 均匀取样 + 末镜）一次性丢给视觉模型，问"是不是同一辆车"，
写 `<W>/storyboard/qa_vehicle.json`。**≥ 9/10 才算过**，不够就补/换车定妆图后重出分镜。

用法:
    python3 qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard
    python3 qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard --print   # 只看上次结果
    python3 qa_vehicle.py ... --sample 9 --subject "fire truck"                        # 覆盖取样数/主体名
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import api  # noqa: E402
import qa_storyboard as Q  # noqa: E402

PROMPT = """这几张图取自同一部儿童动画同一页的不同镜头，画面里都有一辆{subject}。
判断这些图里的{subject}是不是"同一辆车"：驾驶室/机头造型、车身配色与涂装条纹、
部件与车身比例是否一致。机位、景别、朝向不同不算问题。
只返回一行 JSON：{{"same_vehicle": true, "score": 0, "issues": ["..."]}}，score 取 0-10。"""


def subject_from_brief(brief: dict) -> str:
    """从 title 里取英文主体名，如「消防车 (fire truck)」→ fire truck。"""
    m = re.search(r"\(([^)]+)\)", brief.get("title", ""))
    return (m.group(1) if m else brief.get("title", "vehicle")).strip()


def sample_shots(storyboard: Path, n: int) -> list[Path]:
    shots = sorted(storyboard.glob("shot*.png"))
    if not shots:
        raise SystemExit(f"✗ {storyboard} 下没有 shotNN.png")
    if len(shots) <= n:
        return shots
    idx = sorted({round(i * (len(shots) - 1) / (n - 1)) for i in range(n)})
    return [shots[i] for i in idx]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--storyboard", required=True)
    ap.add_argument("--out", default="", help="缺省 <brief 目录>/storyboard/qa_vehicle.json")
    ap.add_argument("--sample", type=int, default=7)
    ap.add_argument("--subject", default="")
    ap.add_argument("--print", dest="show", action="store_true")
    args = ap.parse_args()

    out = Path(args.out) if args.out else Path(args.brief).parent / "storyboard" / "qa_vehicle.json"
    if args.show:
        if not out.is_file():
            raise SystemExit(f"✗ 还没有 {out}")
        print(json.dumps(json.loads(out.read_text(encoding="utf-8")), ensure_ascii=False, indent=1))
        return 0

    brief = api.load_brief(args.brief)
    subject = args.subject or subject_from_brief(brief)
    picks = sample_shots(Path(args.storyboard), args.sample)
    cfg = Q.load_vision_config()
    prompt = PROMPT.format(subject=subject)
    result = Q.parse_json(Q.call_vision(cfg, prompt, picks)) or {}
    score = result.get("score")
    report = {
        "subject": subject,
        "sampled": [p.stem for p in picks],
        "same_vehicle": result.get("same_vehicle"),
        "score": score,
        "issues": result.get("issues", []),
        "ok": bool(result.get("same_vehicle")) and isinstance(score, (int, float)) and score >= 9,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{subject}: same_vehicle={report['same_vehicle']} score={score} "
          f"→ {'✅ 过' if report['ok'] else '✗ 不合格（换/补车定妆图后重出分镜）'}")
    for issue in report["issues"]:
        print(f"  - {issue}")
    print(f"写入 {out}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())