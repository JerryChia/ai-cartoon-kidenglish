#!/usr/bin/env python3
"""生图 / 生视频 网关客户端（凭据不硬编码）。

凭据解析顺序：
  1. 环境变量  MACEY_VIDEO_GATEWAY_URL / MACEY_VIDEO_UPSTREAM / MACEY_VIDEO_API_TOKEN
  2. ~/.macey/asset-config/kids_english_video.yaml
未配置时抛错并提示向用户索取。
"""
from __future__ import annotations

import base64
import json
import mimetypes
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_IMAGE_MODEL = "qwen-image-2.1"
DEFAULT_VIDEO_MODEL = "h3-ref2v"

# 凭据解析顺序（先命中先赢，逐项补齐）：技能自带配置 → 共享网关配置。
# 每项为 (gateway_url, upstream, api_token) 三个变量名。
_ENV_SOURCES: list[tuple[str, str, str]] = [
    ("MACEY_VIDEO_GATEWAY_URL", "MACEY_VIDEO_UPSTREAM", "MACEY_VIDEO_API_TOKEN"),
    ("macey__skills__kids_english_video__gateway_url",
     "macey__skills__kids_english_video__upstream",
     "macey__skills__kids_english_video__api_token"),
    ("macey__skills__r218_video__gateway_url",
     "macey__skills__r218_video__upstream",
     "macey__skills__r218_video__api_token"),
]
_CONFIG_YAMLS: list[Path] = [
    Path.home() / ".macey" / "asset-config" / "kids_english_video.yaml",
    Path.home() / ".macey" / "asset-config" / "r218_video.yaml",
]

_MISSING = (
    "缺少生图/生视频网关配置。请向用户索取网关地址、上游服务名与访问令牌，然后设置：\n"
    "  MACEY_VIDEO_GATEWAY_URL / MACEY_VIDEO_UPSTREAM / MACEY_VIDEO_API_TOKEN\n"
    "或写入 " + " 或 ".join(str(p) for p in _CONFIG_YAMLS) + "（键名 gateway_url / upstream / api_token）。"
)


def load_config() -> tuple[str, str, str]:
    gateway = upstream = token = ""

    for gw_var, up_var, tk_var in _ENV_SOURCES:
        if not gateway:
            gateway = os.environ.get(gw_var, "").strip()
        if not upstream:
            upstream = os.environ.get(up_var, "").strip()
        if not token:
            token = os.environ.get(tk_var, "").strip()

    for yaml_path in _CONFIG_YAMLS:
        if gateway and token:
            break
        if not yaml_path.is_file():
            continue
        text = yaml_path.read_text(encoding="utf-8")
        for key in ("gateway_url", "upstream", "api_token"):
            cur = {"gateway_url": gateway, "upstream": upstream, "api_token": token}[key]
            if cur:
                continue
            m = re.search(rf"^\s*{key}\s*:\s*(\S+)\s*$", text, re.MULTILINE)
            if not m:
                continue
            value = m.group(1).strip().strip("'\"")
            if key == "gateway_url":
                gateway = value
            elif key == "upstream":
                upstream = value
            else:
                token = value

    if not gateway or not token:
        raise SystemExit(_MISSING)
    return gateway.rstrip("/"), (upstream or "imagery"), token


def base_url() -> str:
    gateway, upstream, _ = load_config()
    return f"{gateway}/{upstream}"


def request(url: str, token: str, method: str = "GET", body: dict | None = None,
            timeout: int = 180) -> dict:
    data = None if body is None else json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise SystemExit(f"HTTP {exc.code}: {detail}") from exc


def to_data_uri(path: str | Path) -> str:
    p = Path(path)
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def _poll(kind: str, task_id: str, model: str, token: str, out: Path,
          timeout: int) -> bool:
    url = f"{base_url()}/v1/{kind}/{task_id}?model={model}&response_format=b64_json"
    deadline = time.time() + timeout
    while time.time() < deadline:
        time.sleep(5)
        try:
            state = request(url, token, timeout=180)
        except SystemExit as exc:
            print(f"  轮询异常：{exc}")
            return False
        status = state.get("status")
        if status in ("failed", "error"):
            print(f"  失败：{state.get('error')}")
            return False
        if status == "succeeded":
            data = state.get("data") or []
            if not data:
                return False
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(base64.b64decode(data[0]["b64_json"]))
            return True
    print("  超时")
    return False


def _submit(kind: str, body: dict, token: str, timeout: int) -> str | None:
    try:
        res = request(f"{base_url()}/v1/{kind}", token, "POST", body, timeout=300)
    except SystemExit as exc:
        print(f"  提交失败：{exc}")
        return None
    return res.get("task_id")


def generate_image(prompt: str, out: str | Path, *, model: str = DEFAULT_IMAGE_MODEL,
                   ratio: str = "16:9", tier: str = "standard",
                   refs: list[str | Path] | None = None, seed: int | None = None,
                   timeout: int = 1200) -> bool:
    _, _, token = load_config()
    body: dict = {
        "model": model, "prompt": prompt, "aspect_ratio": ratio,
        "size_tier": tier, "n": 1, "response_format": "b64_json",
    }
    if seed is not None:
        body["seed"] = seed
    if refs:
        body["images"] = [to_data_uri(r) for r in refs]
    task_id = _submit("images", body, token, timeout)
    if not task_id:
        return False
    return _poll("images", task_id, model, token, Path(out), timeout)


def generate_video(prompt: str, out: str | Path, *, model: str = DEFAULT_VIDEO_MODEL,
                   ratio: str = "16:9", tier: str = "standard", duration: float = 4.0,
                   first_frame: str | Path | None = None,
                   refs: list[str | Path] | None = None, seed: int | None = None,
                   timeout: int = 2400) -> bool:
    _, _, token = load_config()
    body: dict = {
        "model": model, "prompt": prompt, "aspect_ratio": ratio, "size_tier": tier,
        "duration_seconds": duration, "n": 1, "response_format": "b64_json",
    }
    if seed is not None:
        body["seed"] = seed
    if first_frame:
        body["image"] = to_data_uri(first_frame)
    if refs:
        body["images"] = [to_data_uri(r) for r in refs]
    task_id = _submit("videos", body, token, timeout)
    if not task_id:
        return False
    return _poll("videos", task_id, model, token, Path(out), timeout)


def map_parallel(items: list, fn, jobs: int = 1) -> None:
    """按并发度 jobs 执行 fn(item)。jobs<=1 时串行；单个任务异常只打印，不中断其余任务。

    并发度建议 2–3：网关会排队，开太多反而更慢（见 references/pitfalls.md #6）。
    """
    if jobs <= 1 or len(items) <= 1:
        for item in items:
            fn(item)
        return
    from concurrent.futures import ThreadPoolExecutor, as_completed

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = {pool.submit(fn, item): item for item in items}
        for fut in as_completed(futures):
            try:
                fut.result()
            except Exception as exc:  # noqa: BLE001
                print(f"  任务失败（{futures[fut]}）：{exc}")


def load_brief(path: str | Path) -> dict:
    """读取剧本简报 JSON：style / character / shots[]。"""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if "shots" not in data:
        raise SystemExit(f"{path} 缺少 shots 字段")
    return data