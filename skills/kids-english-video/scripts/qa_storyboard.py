#!/usr/bin/env python3
"""阶段 3 复核：用视觉模型逐镜体检分镜图，产出结构化 QA 报告。

分镜板（sheet.png）只能看"整体感觉"，看不住单镜里的细节毛病：
冒出第二只角色、多出别的动物、画面里混进人类、方向跑反、场景与剧本不符、
出现文字/水印。本脚本逐镜调用视觉模型，对照 brief.json 的 scene 文案做体检，
把不合格镜次挑出来，供人工只盯这几张（而不是盯 160+ 张）。

用法:
    # 全项目体检（并发 4）
    python3 qa_storyboard.py --brief <分类>/work/page003/brief.json \
        --out <分类>/work/page003/storyboard/qa.json --jobs 4

    # 只体检指定镜 / 强制重跑（默认跳过已判定通过的镜）
    python3 qa_storyboard.py --brief ... --out ... --only shot07,shot12 --force

    # 打印上次结果
    python3 qa_storyboard.py --brief ... --out ... --print

输出 qa.json 结构：
    {"shots": {"shot01": {"ok": true, "count": 1, "others": [], "facing": "left",
                          "expected_facing": "left", "consistency": "ok",
                          "scene_match": "ok", "text": false, "issues": []}},
     "summary": {"total": 20, "pass": 18, "fail": 2, "failed": ["shot07"]}}

判定为"不合格"的硬条件（任一命中即 fail）：
    * 应出现角色的镜：主角数量 != 1；或画面里还有别的动物/人类
    * 空镜（shot['guard'] == false）：画面里出现了角色
    * 画面内有文字/字幕/水印/UI
    * 角色外观与参考图严重不一致（consistency == "bad"）
    * 场景与剧本明显不符（scene_match == "no"）
朝向与期望不一致只记 soft 问题（低角度/背面镜容易误判），不影响 ok。
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import mimetypes
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

# 视觉模型配置解析顺序（先命中先赢，逐项补齐）：
#   1. 本技能专用配置  macey__skills__kids_english_video__vision_url/vision_key/vision_model
#   2. 通用识图技能     macey__skills__image_recognize__url/key/model
#   3. 共享识图技能     macey__skills__volcengine_image_recognize__url/key/model
#   4. 平台 LLM 配置    macey__llm__HISENSE_QWEN35_397B__url/key/model
#   5. 平台 LLM 配置    macey__llm__QWEN35_397B__url/key/model
_ENV_SOURCES: list[tuple[str, str, str]] = [
    ("macey__skills__kids_english_video__vision_url",
     "macey__skills__kids_english_video__vision_key",
     "macey__skills__kids_english_video__vision_model"),
    ("macey__skills__image_recognize__url",
     "macey__skills__image_recognize__key",
     "macey__skills__image_recognize__model"),
    ("macey__skills__volcengine_image_recognize__url",
     "macey__skills__volcengine_image_recognize__key",
     "macey__skills__volcengine_image_recognize__model"),
    ("macey__llm__HISENSE_QWEN35_397B__url",
     "macey__llm__HISENSE_QWEN35_397B__key",
     "macey__llm__HISENSE_QWEN35_397B__model"),
    ("macey__llm__QWEN35_397B__url",
     "macey__llm__QWEN35_397B__key",
     "macey__llm__QWEN35_397B__model"),
]
# yaml 兜底：键名 (url, key, model)
_YAML_SOURCES: list[tuple[Path, tuple[str, str, str]]] = [
    (Path.home() / ".macey" / "asset-config" / "kids_english_video.yaml",
     ("vision_url", "vision_key", "vision_model")),
    (Path.home() / ".macey" / "asset-config" / "image_recognize.yaml",
     ("url", "key", "model")),
]

_MISSING = (
    "缺少视觉模型配置。请设置以下任一组环境变量（url/key/model 三项齐全）：\n"
    "  macey__skills__kids_english_video__vision_url / __vision_key / __vision_model\n"
    "  macey__skills__image_recognize__url / __key / __model\n"
    "或写入 ~/.macey/asset-config/kids_english_video.yaml（键名 vision_url/vision_key/vision_model）。"
)

PROMPT = """你是儿童动画分镜质检员。图 1 是角色定妆参考图，图 2 是待检查的分镜画面。

本镜剧本要求：
- 画面内容：{scene}
- 主角朝向：{facing_cn}
- 是否空镜（画面内不应出现任何角色）：{guard_cn}

请只根据你实际看到的内容核对，不要脑补、不要客套。逐项检查：
1. count：主角在图 2 中出现了几次（整数，含镜像复制、半身重复、疑似分身）。
2. others：图 2 中出现的其它动物或人类，逐个列名字（没有就给空数组；模糊的"远处小动物"也算）。
3. facing：主角头部的朝向，取值 left / right / front / back / none。
   注意：3/4 侧身、能看到一只眼的正脸都按**头部（喙/鼻/脸）实际指向**记，不要因为看到两只眼就记 front；
   只有鼻子/喙正对镜头才算 front。
4. consistency：主角外观与图 1 参考图是否一致（毛色、花纹、体型、有无项圈饰品），取值 ok / minor / bad。
5. scene_match：图 2 内容与"画面内容"是否相符，取值 ok / weak / no：
   - ok：主体、动作、关键道具都对得上
   - weak：主体和动作对得上，只是背景元素、次要道具、光线方向、机位高低有小出入
   - no：主体不对、动作不对、画面里没有主角、或主体明显站在了错误的半边
   判断标准要务实：背景小道具、光从左上还是右上、机位高一点低一点，都只算 weak，不要算 no。
6. text：图 2 中是否有文字、字幕、水印、UI 元素、画面边框，true / false。
7. issues：用中文列出所有问题，每条一句话；没有问题就给空数组。

只输出一行 JSON，不要 markdown 代码块，不要解释：
{{"count": 1, "others": [], "facing": "left", "consistency": "ok", "scene_match": "ok", "text": false, "issues": []}}"""

VEHICLE_PROMPT = """你是儿童交通工具动画的分镜质检员。待检查画面中的固定主角是约六岁的小男孩，黄色上衣、蓝色背带裤、红白鞋。{reference_note}

本镜首帧要求：{scene}
主角朝向：{facing_cn}。主角应出现次数：{boy_count}。

请按画面实际内容判断，尤其核对交通工具类型、数量、零件位置、人物安全距离以及是否有多余儿童。成人司机、医护、消防员、工人、乘客只有在符合场景时才算合理；不要因为他们出现就一律判错。仪表刻度、车牌空白框、合理的车辆标志不是字幕或水印；生成的杂字、浮空标签、错误拼写算多余文字。

只返回一行 JSON：
{{"count": 0, "others": [], "unexpected_others": [], "facing": "none", "consistency": "ok", "scene_match": "ok", "text": false, "issues": []}}

字段说明：count 只数与固定主角相同的小男孩；others 列出其它可见人或动物；unexpected_others 只列与本镜场景不符的额外人或动物，特别是多余儿童；consistency 为主角外观是否匹配参考图，取 ok/minor/bad（主角不出现时取 ok）；scene_match 为主体、关键部件、动作与场景是否匹配，取 ok/weak/no；text 只在出现生成杂字、浮空标签、字幕或水印时为 true；issues 用中文列出具体问题。"""


def load_vision_config() -> dict:
    url = key = model = ""
    for u, k, m in _ENV_SOURCES:
        url = url or os.environ.get(u, "").strip()
        key = key or os.environ.get(k, "").strip()
        model = model or os.environ.get(m, "").strip()
    for yaml_path, keys in _YAML_SOURCES:
        if url and key:
            break
        if not yaml_path.is_file():
            continue
        text = yaml_path.read_text(encoding="utf-8")
        vals = {}
        for name in keys:
            hit = re.search(rf"^\s*{name}\s*:\s*(\S+)\s*$", text, re.MULTILINE)
            vals[name] = hit.group(1).strip().strip("'\"") if hit else ""
        url = url or vals[keys[0]]
        key = key or vals[keys[1]]
        model = model or vals[keys[2]]
    if not url or not key:
        raise SystemExit(_MISSING)
    return {"url": url, "key": key, "model": model or "qwen3-5-397b"}


def data_uri(path: Path, max_side: int = 1024) -> str:
    """图片转 data URI；有 PIL 时先缩到 max_side 长边，省带宽、更快出结果。"""
    try:
        from PIL import Image  # noqa: PLC0415
    except ImportError:
        mime = mimetypes.guess_type(path.name)[0] or "image/png"
        return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"

    with Image.open(path) as im:
        im = im.convert("RGB")
        if max(im.size) > max_side:
            scale = max_side / max(im.size)
            im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=88)
    return f"data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}"


def parse_json(text: str) -> dict | None:
    if not text:
        return None
    text = re.sub(r"^```[a-zA-Z]*|```$", "", text.strip(), flags=re.MULTILINE).strip()
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        return None
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError:
        return None


def _post(cfg: dict, body: dict, timeout: int) -> str:
    req = urllib.request.Request(cfg["url"], data=json.dumps(body).encode("utf-8"), method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {cfg['key']}")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode("utf-8") or "{}")
    choice = (payload.get("choices") or [{}])[0]
    return (choice.get("message") or {}).get("content") or ""


def call_vision(cfg: dict, prompt: str, images: list[Path], timeout: int = 300,
                retries: int = 2) -> str:
    """调视觉模型拿 JSON 文本。

    默认关掉思考（chat_template_kwargs.enable_thinking=false）：思考链会吃掉
    max_tokens 导致 content 为空（见 references/pitfalls.md #22），关掉后 1 秒出结果。
    关思考若仍返回空（网关不认该参数时），退回开思考 + 大 token 上限再试一次。
    """
    content = [{"type": "text", "text": prompt}]
    for p in images:
        content.append({"type": "image_url", "image_url": {"url": data_uri(p)}})
    base = {
        "model": cfg["model"],
        "messages": [{"role": "user", "content": content}],
        "temperature": 0.1,
    }
    variants = [
        {**base, "max_tokens": 1024, "chat_template_kwargs": {"enable_thinking": False}},
        {**base, "max_tokens": 4096},
    ]
    last = ""
    for variant in variants:
        for attempt in range(retries + 1):
            try:
                text = _post(cfg, variant, timeout)
                if text.strip():
                    return text
                last = "模型返回空 content（可能是思考链占满 token 上限）"
            except urllib.error.HTTPError as exc:
                last = f"HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')[:200]}"
            except Exception as exc:  # noqa: BLE001
                last = f"{type(exc).__name__}: {exc}"
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(last or "未知错误")


def expected_facing(shot: dict) -> str:
    scene = shot.get("scene", "").upper()
    if re.search(r"FACING LEFT|FACING THE LEFT|FACES LEFT|TOWARD THE LEFT", scene):
        return "left"
    if re.search(r"FACING RIGHT|FACING THE RIGHT|FACES RIGHT|TOWARD THE RIGHT", scene):
        return "right"
    return ""


def judge(shot: dict, verdict: dict) -> tuple[bool, list[str]]:
    """按硬条件判定；返回 (ok, hard_issues)。"""
    guard = bool(shot.get("guard", True))
    hard: list[str] = []
    count = verdict.get("count")
    others = verdict.get("others") or []

    if guard:
        if count != 1:
            hard.append(f"主角出现 {count} 次（应为 1 次）")
        if others:
            hard.append("画面里还有其它动物/人类：" + "、".join(str(o) for o in others))
    else:
        if count not in (0, None):
            hard.append(f"空镜里出现了 {count} 只角色（应为 0）")
        if others:
            hard.append("空镜里出现了其它动物/人类：" + "、".join(str(o) for o in others))

    if verdict.get("text"):
        hard.append("画面内有文字/水印/UI 元素")
    if verdict.get("consistency") == "bad":
        hard.append("角色外观与参考图严重不一致")
    if verdict.get("scene_match") == "no":
        hard.append("画面内容与剧本明显不符")
    return (not hard), hard


def judge_vehicle(shot: dict, verdict: dict) -> tuple[bool, list[str]]:
    """交通工具分镜：锁定小男孩数量，并区分必要成人与多余人物。"""
    guard = bool(shot.get("guard", True))
    count = verdict.get("count")
    hard: list[str] = []
    if guard and count != 1:
        hard.append(f"小男孩出现 {count} 次（应为 1 次）")
    if not guard and count not in (0, None):
        hard.append(f"不应出现小男孩，实际 {count} 次")
    unexpected = verdict.get("unexpected_others") or []
    if unexpected:
        hard.append("多余人物/动物：" + "、".join(str(x) for x in unexpected))
    if verdict.get("text"):
        hard.append("画面内有生成杂字/浮空标签/水印")
    if verdict.get("consistency") == "bad" and guard:
        hard.append("小男孩外观与参考图严重不一致")
    if verdict.get("scene_match") == "no":
        hard.append("画面内容与剧本明显不符")
    return (not hard), hard


def check_one(shot: dict, sid: str, cfg: dict, ref: Path | None, img: Path,
              vehicle_mode: bool = False,
              retries: int = 2) -> dict:
    guard = bool(shot.get("guard", True))
    exp = expected_facing(shot)
    facing_cn = {"left": "朝画面左侧", "right": "朝画面右侧"}.get(exp, "未指定")
    if vehicle_mode:
        prompt = VEHICLE_PROMPT.format(
            scene=shot.get("scene", ""), facing_cn=facing_cn,
            boy_count=1 if guard else 0,
            reference_note="图 1 是小男孩定妆参考图，图 2 是分镜画面。" if guard and ref else "图 1 是待检查的分镜画面。",
        )
    else:
        prompt = PROMPT.format(scene=shot.get("scene", ""), facing_cn=facing_cn,
                               guard_cn="是（不应出现角色）" if not guard else "否（应出现主角 1 只）")
    images = [img] if (not guard or ref is None) else [ref, img]

    record: dict = {"ok": None, "expected_facing": exp, "guard": guard}
    try:
        raw = call_vision(cfg, prompt, images, retries=retries)
        verdict = parse_json(raw)
    except Exception as exc:  # noqa: BLE001
        record.update(ok=None, issues=[f"视觉调用失败：{exc}"], raw="")
        return record

    if verdict is None:
        record.update(ok=None, issues=["模型未返回可解析的 JSON"], raw=raw[:400])
        return record

    ok, hard = (judge_vehicle(shot, verdict) if vehicle_mode else judge(shot, verdict))
    soft: list[str] = []
    got = verdict.get("facing")
    if exp and got in ("left", "right") and got != exp:
        soft.append(f"朝向为 {got}，剧本要求 {exp}")
    if verdict.get("consistency") == "minor":
        soft.append("角色外观与参考图有轻微差异")
    if verdict.get("scene_match") == "weak":
        soft.append("画面内容与剧本只是大致相符")

    record.update(
        ok=ok,
        count=verdict.get("count"),
        others=verdict.get("others") or [],
        unexpected_others=verdict.get("unexpected_others") or [],
        facing=got,
        consistency=verdict.get("consistency"),
        scene_match=verdict.get("scene_match"),
        text=bool(verdict.get("text")),
        model_issues=verdict.get("issues") or [],
        hard_issues=hard,
        soft_issues=soft,
        issues=hard + soft,
    )
    return record


def summarize(ids: list[str], records: dict) -> dict:
    """汇总：accepted 的镜次从 fail 里移出（用户已明确接受，不再算待办）。"""
    def rec(i):
        return records.get(i) or {}

    failed = [i for i in ids if rec(i).get("ok") is False and not rec(i).get("accepted")]
    accepted = [i for i in ids if rec(i).get("accepted")]
    unknown = [i for i in ids if rec(i).get("ok") is None]
    return {
        "total": len(ids),
        "pass": sum(1 for i in ids if rec(i).get("ok") is True),
        "fail": len(failed),
        "unknown": len(unknown),
        "failed": failed,
        "unknown_shots": unknown,
        "accepted": accepted,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--out", required=True, help="qa.json 输出路径")
    ap.add_argument("--storyboard", default="", help="分镜图目录，缺省 <out>/..")
    ap.add_argument("--ref", default="", help="角色参考图，缺省 <storyboard>/../character/ref.png")
    ap.add_argument("--only", default="")
    ap.add_argument("--force", action="store_true", help="已判定通过的镜也重跑")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--retries", type=int, default=2)
    ap.add_argument("--print", dest="do_print", action="store_true", help="只打印已有报告")
    ap.add_argument("--accept", default="",
                    help="逗号分隔的镜次：标记为'已接受'（不调模型、不改图），从 summary.fail 移出")
    args = ap.parse_args()

    brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    out_path = Path(args.out)
    storyboard = Path(args.storyboard) if args.storyboard else out_path.parent
    ref_path = Path(args.ref) if args.ref else storyboard.parent / "character" / "ref.png"
    ref = ref_path if ref_path.is_file() else None

    report: dict = {"brief": str(args.brief), "shots": {}, "summary": {}}
    if out_path.is_file():
        try:
            old = json.loads(out_path.read_text(encoding="utf-8"))
            report["shots"] = old.get("shots", {})
            report["model"] = old.get("model")
        except json.JSONDecodeError:
            pass

    ids = [s["id"] for s in brief["shots"]]

    if args.accept:
        accepted = [s.strip() for s in args.accept.split(",") if s.strip()]
        for sid in accepted:
            rec = report["shots"].get(sid)
            if rec is None:
                raise SystemExit(f"{sid} 还没有体检记录，先跑一次体检再 --accept")
            rec["accepted"] = True
            rec["accepted_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        report["summary"] = summarize(ids, report["shots"])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print("已接受：" + ", ".join(accepted))
        print(f"剩余不合格 {report['summary']['fail']} 镜；报告已更新 {out_path}")
        return 0

    if args.do_print:
        for sid, rec in report["shots"].items():
            flag = "OK  " if rec.get("ok") else ("????" if rec.get("ok") is None else "FAIL")
            print(f"{flag} {sid} {'; '.join(rec.get('issues') or [])}")
        return 0

    cfg = load_vision_config()
    report["model"] = cfg["model"]
    report["checked_at"] = time.strftime("%Y-%m-%d %H:%M:%S")

    only = {s.strip() for s in args.only.split(",") if s.strip()}
    pending: list[tuple[dict, str, Path]] = []
    for shot in brief["shots"]:
        sid = shot["id"]
        if only and sid not in only:
            continue
        img = storyboard / f"{sid}.png"
        if not img.is_file():
            print(f"跳过 {sid}：没有 {img}")
            continue
        if not args.force and (report["shots"].get(sid) or {}).get("ok") is True:
            print(f"跳过 {sid}（已通过）")
            continue
        pending.append((shot, sid, img))

    lock = __import__("threading").Lock()

    def run(item: tuple[dict, str, Path]) -> None:
        shot, sid, img = item
        t0 = time.time()
        rec = check_one(shot, sid, cfg, ref, img,
                        vehicle_mode=brief.get("qa_mode") == "vehicle_storyboard",
                        retries=args.retries)
        rec["checked_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        with lock:
            report["shots"][sid] = rec
            flag = "OK  " if rec["ok"] else ("????" if rec["ok"] is None else "FAIL")
            detail = "; ".join(rec.get("issues") or [])
            print(f"{flag} {sid} ({time.time() - t0:.1f}s) {detail}", flush=True)

    sys.path.insert(0, str(Path(__file__).parent))
    import api  # noqa: E402

    api.map_parallel(pending, run, args.jobs)

    ids = [s["id"] for s in brief["shots"]]
    report["summary"] = summarize(ids, report["shots"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    s = report["summary"]
    print(f"\n{s['total']} 镜：通过 {s['pass']}，不合格 {s['fail']}，未判定 {s['unknown']}，已接受 {len(s['accepted'])}")
    if s["failed"]:
        print("不合格：" + ", ".join(s["failed"]))
    if s["accepted"]:
        print("已接受：" + ", ".join(s["accepted"]))
    if s["unknown_shots"]:
        print("未判定：" + ", ".join(s["unknown_shots"]))
    print(f"报告已写入 {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
