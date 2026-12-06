#!/usr/bin/env python3
"""生图网关吞吐探测：量不同并发档下的单张延迟与吞吐，用来定 --jobs。

用法:
    python3 bench_gateway.py                                  # 纯提示词，jobs 1,3,6
    python3 bench_gateway.py --ref <W>/character/ref.png      # 带参考图（G3 真实场景，<W> = work/pageNNN）
    python3 bench_gateway.py --jobs 3 --count 6 --model qwen-image-2.1
    python3 bench_gateway.py --json                           # 机器可读

结论参考 references/throughput.md。换网关 / 换模型 / 网关负载变化后重跑本脚本，
不要沿用旧数字。
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api  # noqa: E402

PROMPT = (
    "Stylised 2.5D cartoon animation. A cute chibi animal standing on grass in a sunny garden, "
    "clean uniform outlines, soft cel shading. EXACTLY ONE character in the entire frame. "
    "No second copy of the character, no other animals, no humans. "
    "MEDIUM SHOT. Cinematic 16:9 frame, no text, no labels, no watermark."
)


def run_round(tag: str, jobs: int, count: int, model: str, tier: str,
              refs: list[Path] | None, out_dir: Path, timeout: int) -> dict:
    times: list[float] = []

    def one(i: int) -> None:
        t0 = time.time()
        ok = api.generate_image(PROMPT, out_dir / f"{tag}_j{jobs}_{i:02d}.png", model=model,
                                tier=tier, refs=refs, timeout=timeout)
        dt = time.time() - t0
        times.append(dt)
        print(f"  [{tag} j{jobs}] #{i} ok={ok} {dt:.1f}s", flush=True)

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(one, range(count)))
    wall = time.time() - t0
    return {
        "jobs": jobs, "count": count, "wall_s": round(wall, 1),
        "per_image_s": [round(t, 1) for t in times],
        "median_s": round(statistics.median(times), 1) if times else None,
        "max_s": round(max(times), 1) if times else None,
        "throughput_per_min": round(count / wall * 60, 2) if wall else None,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="qwen-image-2.1")
    ap.add_argument("--tier", default="standard")
    ap.add_argument("--jobs", default="1,3,6", help="并发档，逗号分隔")
    ap.add_argument("--count", type=int, default=3, help="每档请求数")
    ap.add_argument("--ref", default="", help="参考图路径；给了就是 G3 的真实场景")
    ap.add_argument("--out", default="/tmp/gateway_bench")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    refs = [Path(args.ref)] if args.ref else None
    if refs and not refs[0].is_file():
        raise SystemExit(f"参考图不存在：{refs[0]}")
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    tag = "ref" if refs else "plain"

    print(f"模型 {args.model} / tier {args.tier} / 场景 {tag} / 每档 {args.count} 张", flush=True)
    rows = [run_round(tag, int(j), args.count, args.model, args.tier, refs, out_dir, args.timeout)
            for j in args.jobs.split(",") if j.strip()]

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    print(f"\n场景 {tag}（模型 {args.model}）")
    print(f"{'并发':>4} {'墙钟(s)':>8} {'中位(s)':>8} {'最慢(s)':>8} {'吞吐(张/分)':>12}")
    for r in rows:
        print(f"{r['jobs']:>4} {r['wall_s']:>8} {r['median_s']:>8} {r['max_s']:>8} "
              f"{r['throughput_per_min']:>12}")
    print(f"\n图存到 {out_dir}/；把这张表更新进 references/throughput.md。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())