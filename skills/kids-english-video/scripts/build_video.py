#!/usr/bin/env python3
"""阶段 7：合成成片（裁剪 + 字幕叠加 + 可选配音 + 背景音乐 + 拼接）。

一次出两份成片，同一条时间轴、同一套字幕：
    final/movie.mp4   字幕烧录版 —— 发行用，任何播放器/平台都能看到字幕
    final/movie.mkv   内封 ASS 软字幕版 —— 二创用，字幕可开关、可直接替换

配音默认走 `--voice flow`：每句从镜起点 +0.30s 起播，**若上一句还没说完就顺延到后面镜头的空白里**，
不再把句尾硬切掉（旧行为可用 `--voice cut` 复现）。代价是句子会相对画面/字幕往后漂一点，
漂多少见运行日志里的「顺延」统计。

字幕源 `subs/movie.ass` 是纯文本（一行一句），由本脚本按**实际成片时长**生成，
所以改台词后重跑本脚本即可，不必手改时间码。样式来自 `subtitle_style.py`，与
烧录版共用，两条产物不会漂移。

用法:
    python3 build_video.py --brief <项目>/brief.json --project <项目>
                           [--out final/movie.mp4] [--soft-out final/movie.mkv]
                           [--no-soft] [--no-bgm]

项目目录约定:
    storyboard/  clips/  subs/  music/  voice/(可选)  parts/  final/
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import wave
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subtitle_style as st  # noqa: E402

FPS = 24
LEAD_SILENCE = 0.30
VOICE_GAP = 0.30          # 相邻两句配音之间至少留的空白
VOICE_SPILL = 0.60        # 一句配音最多允许越过自己镜尾多少秒（越界部分占后面的空白）
VOICE_DRIFT = 1.00        # 顺延超过这么多秒，就启用轻微变速把漂移压回去
VOICE_TEMPO_MAX = 1.25    # 变速上限（1.0 = 不变速）
VOICE_GAIN = 1.0
BGM_GAIN = 0.16


def run(cmd: list[str]) -> None:
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit(f"命令失败：{' '.join(cmd[:8])}...\n{res.stderr[-1200:]}")


def probe_duration(path: Path) -> float:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True,
    )
    return float(res.stdout.strip())


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as fh:
        return fh.getnframes() / fh.getframerate()


# ———————————————————————— 软字幕源（ASS） ————————————————————————

@lru_cache(maxsize=None)
def _font(path: str, size: int, index: int = 0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.load_default()


def _text_width(text: str, font) -> int:
    draw = ImageDraw.Draw(Image.new("L", (8, 8)))
    box = draw.textbbox((0, 0), text, font=font, stroke_width=0)
    return box[2] - box[0]


def _ass_time(t: float) -> str:
    cs = int(round(t * 100))
    hh, rem = divmod(cs, 360000)
    mm, rem = divmod(rem, 6000)
    ss, cs = divmod(rem, 100)
    return f"{hh}:{mm:02d}:{ss:02d}.{cs:02d}"


def sub_windows(shots: list[dict], lengths: dict[str, float],
                plan: list[dict] | None) -> dict[str, tuple[float, float]] | None:
    """字幕显示窗口（时间轴的唯一出处之三）：**字幕跟着配音走**。

    窗口 = [镜起点 + 该句顺延量, max(镜终点, 配音念完)]，再截到「下一处有效文字」的开头。
    - 没顺延、配音也没越过镜尾：窗口就是整镜 —— 与老行为完全一致；
    - 顺延了：整个窗口跟着往后挪，顺延多少就挪多少（字幕不再早于声音出现）；
    - 配音越过镜尾继续念：窗口右端伸到配音念完，字幕不会在声音还在念时就消失；
    - 万一伸过去撞上下一句字幕（后面有文字冲突）：在下一句字幕开头停住，
      保证屏幕上同一时刻只有一处字幕。
    返回 {shot_id: (start, end)}；plan 为空则返回 None（退化成整镜）。
    """
    starts: dict[str, float] = {}
    t = 0.0
    for s in shots:
        starts[s["id"]] = t
        t += lengths[s["id"]]
    win: dict[str, list[float]] = {}
    if plan:
        for p in plan:
            ss = p["shot_start"]
            win[p["shot"]] = [ss + p["shift"],
                              max(ss + p["shot_len"], p["start"] + p["dur"])]
    for s in shots:                      # 有台词但没配音文件的镜：退化成整镜，别丢字幕
        sid = s["id"]
        if sid not in win and (s.get("sub_en") or s.get("sub_cn")):
            win[sid] = [starts[sid], starts[sid] + lengths[sid]]
    if not win:
        return None
    order = sorted(win, key=lambda sid: win[sid][0])
    for i in range(len(order) - 1):
        nxt = win[order[i + 1]][0]
        if win[order[i]][1] > nxt:
            win[order[i]][1] = nxt
    return {sid: (round(v[0], 3), round(v[1], 3)) for sid, v in win.items()}


def overlays_by_shot(shots: list[dict], lengths: dict[str, float],
                     windows: dict[str, tuple[float, float]] | None
                     ) -> dict[str, list[tuple[str, float, float]]]:
    """把绝对字幕窗口摊到各镜片段上：一句字幕可能跨镜显示，则前后两段各叠它一段。"""
    starts: dict[str, float] = {}
    t = 0.0
    for s in shots:
        starts[s["id"]] = t
        t += lengths[s["id"]]
    res: dict[str, list[tuple[str, float, float]]] = {s["id"]: [] for s in shots}
    for sid, (a, b) in (windows or {}).items():
        for s in shots:
            ps = starts[s["id"]]
            x, y = max(a, ps), min(b, ps + lengths[s["id"]])
            if y - x > 0.001:
                res[s["id"]].append((sid, round(x - ps, 3), round(y - ps, 3)))
    for v in res.values():
        v.sort(key=lambda o: o[1])
    return res


def write_ass(brief: dict, lengths: dict[str, float], out: Path,
              w: int = 1344, h: int = 768,
              windows: dict[str, tuple[float, float]] | None = None) -> Path:
    """按各镜实际时长生成双语 ASS 软字幕；时间轴与烧录版逐镜一致（含字幕顺延窗口）。

    字号用 st.ass_*_size()（含播放器侧补偿），但居中用的 x 仍按烧录版字号量宽 ——
    补偿后 libass 的实际渲染宽度≈PIL 宽度，于是两者视觉居中一致。
    超宽的英文行由 st.fit_en_size() 缩字号（与烧录版同一套策略），缩过的行在事件里用
    `\fs` 覆盖 Style 的字号；没缩的字号的行不写 `\fs`，输出与旧版逐字节一致。
    """
    f_cn = _font(st.FONT_CN, st.cn_size(w), st.FONT_CN_INDEX)
    y_en, y_cn = st.base_y(h), st.cn_y(h)
    base_en = st.en_size(w)

    def _en_width(text: str, size: int) -> int:
        return _text_width(text, _font(st.FONT_EN, size, st.FONT_EN_INDEX))

    head = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {w}\n"
        f"PlayResY: {h}\n"
        "WrapStyle: 2\n"
        "ScaledBorderAndShadow: yes\n"
        "\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour,"
        " BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle,"
        " BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: EN,{st.ASS_FONT_EN},{st.ass_en_size(w)},&H00FFFFFF,&H00FFFFFF,&H00000000,"
        f"&H00000000,-1,0,0,0,100,100,0,0,1,{st.en_stroke(w)},0,7,0,0,0,0\n"
        f"Style: CN,{st.ASS_FONT_CN},{st.ass_cn_size(w)},&H00FFFFFF,&H00FFFFFF,&H00000000,"
        f"&H00000000,-1,0,0,0,100,100,0,0,1,{st.cn_stroke(w)},0,7,0,0,0,0\n"
        "\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )

    rows: list[str] = []
    t = 0.0
    for shot in brief["shots"]:
        start, end = t, t + lengths[shot["id"]]
        t = end
        if windows and shot["id"] in windows:      # 字幕跟着配音走
            start, end = windows[shot["id"]]
        en, cn = shot.get("sub_en"), shot.get("sub_cn")
        en_size = st.fit_en_size(en, w, _en_width) if en else base_en
        en_font = _font(st.FONT_EN, en_size, st.FONT_EN_INDEX) if en else None
        for style, text, font, y in (("EN", en, en_font, y_en),
                                     ("CN", cn, f_cn, y_cn)):
            if not text:
                continue
            x = max(0, (w - _text_width(text, font)) // 2)
            fs = ""
            if style == "EN" and en_size != base_en:   # 只有缩过字号的行才覆盖
                fs = f"\\fs{round(en_size * st.ASS_EN_SIZE_BOOST)}"
            rows.append(f"Dialogue: 0,{_ass_time(start)},{_ass_time(end)},{style},,0,0,0,,"
                        f"{{\\an7\\pos({x},{y}){fs}}}{text}")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + "\n".join(rows) + "\n", encoding="utf-8")
    return out


# ———————————————————————— 逐镜合成 ————————————————————————

def _schedule(shots: list[dict], lengths: dict[str, float], voice: Path, gap: float,
              spill: float, tempo_max: float, total: float) -> list[dict]:
    """一趟排布。tempo_max>1 时，长过「本镜 + spill」的句子先轻微变速压一压。

    最后一句配音比较特殊：它后面没有别的句子了，整段片尾都是它的余量，所以按「到片尾为止」算。
    """
    last_voiced = next((s["id"] for s in reversed(shots) if (voice / f"{s['id']}.wav").is_file()),
                       None)
    plan: list[dict] = []
    t = 0.0
    prev_end: float | None = None
    for shot in shots:
        sid = shot["id"]
        shot_start = t
        t += lengths[sid]
        vo = voice / f"{sid}.wav"
        if not vo.is_file():
            continue
        vd = wav_duration(vo)
        tempo = 1.0
        room = lengths[sid] - LEAD_SILENCE + spill
        if sid == last_voiced:
            # 最后一句后面没有别的句子了，越界就是被片尾切掉，所以不留 spill
            room = min(room, total - (shot_start + LEAD_SILENCE))
        if tempo_max > 1.0 and vd > room:
            tempo = min(vd / room, tempo_max)
            vd = vd / tempo
        natural = shot_start + LEAD_SILENCE
        start = natural if prev_end is None else max(natural, prev_end + gap)
        plan.append({"shot": sid, "start": start, "dur": vd, "shift": start - natural,
                     "tempo": tempo, "shot_start": shot_start, "shot_len": lengths[sid]})
        prev_end = start + vd
    return plan


def voice_plan(shots: list[dict], lengths: dict[str, float], voice: Path,
               gap: float = VOICE_GAP, spill: float = VOICE_SPILL,
               drift_budget: float = VOICE_DRIFT,
               tempo_max: float = VOICE_TEMPO_MAX
               ) -> tuple[list[dict], float]:
    """配音排布（时间轴的唯一出处之二）。

    每句从「镜起点 + LEAD_SILENCE」起播；**若上一句还没说完，就顺延到「上一句结束 + gap」**，
    也就是让声音往后面的镜头延伸、把那里的空白占住，而不是把句尾硬切掉。

    顺延会让声音相对画面往后漂。漂得太多（超过 drift_budget）就先给长句轻微变速（上限 tempo_max）
    再排一遍 —— 变速比漂移和切句都轻。返回 (plan, 最后一句结束时刻)；
    plan 每项：{shot, start, dur, shift, tempo, shot_start, shot_len}。
    """
    total = sum(lengths.values())
    pure = _schedule(shots, lengths, voice, gap, spill, 1.0, total)
    if not pure:
        return [], 0.0

    def score(plan: list[dict]) -> tuple[float, float]:
        over = sum(max(0.0, p["start"] + p["dur"] - total) for p in plan)
        return (round(over, 2), round(max((p["shift"] for p in plan), default=0.0), 2))

    plan = pure
    # 纯顺延要么漂太多、要么有句子会撞到片尾，才值得动变速（变速比漂移和切句都轻）
    if tempo_max > 1.0 and (score(pure)[0] > 0 or score(pure)[1] > drift_budget):
        fast = _schedule(shots, lengths, voice, gap, spill, tempo_max, total)
        if score(fast) < score(pure):
            plan = fast
    return plan, max(p["start"] + p["dur"] for p in plan)


def build_audio(plan: list[dict], total: float, voice: Path,
                bgm: Path | None, out: Path) -> Path:
    """把各句配音按排布铺成一条连续音轨（+ 背景音乐），整条轨长 = 成片时长。

    逐句 `adelay` 到起播时刻（需要变速的先 atempo），句子之间不重叠（排布已保证间隔 >= gap），
    所以 `amix normalize=0` 只是把它们摆到同一条轨上，不改变音量。
    """
    inputs: list[str] = []
    for item in plan:
        inputs += ["-i", str(voice / f"{item['shot']}.wav")]
    fc = []
    for i, item in enumerate(plan):
        speed = f"atempo={item['tempo']:.4f}," if item["tempo"] > 1.001 else ""
        fc.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,{speed}"
                  f"adelay={int(round(item['start'] * 1000))}:all=1,volume={VOICE_GAIN}[v{i}]")
    fc.append("".join(f"[v{i}]" for i in range(len(plan)))
              + f"amix=inputs={len(plan)}:duration=longest:normalize=0,apad,"
                f"atrim=0:{total:.3f}[mix]")
    if bgm is not None:
        n = len(plan)
        inputs += ["-i", str(bgm)]
        fc.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=mono,volume={BGM_GAIN},"
                  f"afade=t=out:st={total - 2:.2f}:d=2[m]")
        fc.append(f"[mix][m]amix=inputs=2:duration=first:normalize=0,atrim=0:{total:.3f}[a]")
    else:
        fc.append("[mix]anull[a]")

    out.parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc),
         "-map", "[a]", "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", str(out)])
    return out


def build_part(shot: dict, length: float, clips: Path, subs: Path, voice: Path,
               parts: Path, burn: bool = True, voice_audio: bool = True,
               overlays: list[tuple[str, float, float]] | None = None) -> Path:
    """burn=True 叠字幕 PNG（发行版）；burn=False 只裁剪（软字幕版底片）。
    overlays 给出本镜要叠的字幕 (字幕所属镜号, 本镜内起, 本镜内止) —— 一句字幕顺延跨镜时，
    它会在前后两段各叠自己的一段；None 表示按老行为「整镜叠本镜字幕」。
    voice_audio=False 时本镜不带配音，只铺静音轨（音轨由 build_audio 统一铺）。"""
    sid = shot["id"]
    out = parts / f"{sid}.mp4"
    clip = clips / f"{sid}.mp4"
    vo = voice / f"{sid}.wav"
    if overlays is None:
        overlays = [(sid, 0.0, length)]

    inputs = ["-i", str(clip)]
    fc = [f"[0:v]trim=0:{length:.3f},setpts=PTS-STARTPTS,fps={FPS},setsar=1[base]"]
    cur, n_in = "base", 1
    if burn:
        for k, (osid, a, b) in enumerate(overlays):
            sub = subs / f"{osid}.png"
            if not sub.is_file():
                continue
            inputs += ["-i", str(sub)]
            nxt = f"ov{k}"
            fc.append(f"[{cur}][{n_in}:v]overlay=0:0:format=auto:"
                      f"enable='between(t,{a:.3f},{b:.3f})'[{nxt}]")
            cur, n_in = nxt, n_in + 1
    fc.append(f"[{cur}]null[v]")

    if voice_audio and vo.is_file():
        inputs += ["-i", str(vo)]
        d = int(LEAD_SILENCE * 1000)
        fc.append(f"[{n_in}:a]adelay={d}|{d},volume={VOICE_GAIN},apad,"
                  f"atrim=0:{length:.3f},asetpts=PTS-STARTPTS[a]")
    else:
        fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{length:.3f}[a]")

    run(["ffmpeg", "-y", "-v", "error", *inputs,
         "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-t", f"{length:.3f}",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "1",
         str(out)])
    return out


def compute_lengths(shots: list[dict], clips: Path, voice: Path) -> dict[str, float]:
    """各镜实际时长（时间轴的唯一出处）。

    规则：目标时长 / 配音+留白 / 素材可用长度 三者取小，末尾再受素材上限截断。
    返回 {shot_id: 秒}，保留 3 位小数；成片逐镜时长与这里**逐镜一致**。
    """
    lengths: dict[str, float] = {}
    for shot in shots:
        sid, target = shot["id"], float(shot["duration"])
        avail = probe_duration(clips / f"{sid}.mp4")
        length = target
        vo = voice / f"{sid}.wav"
        if vo.is_file():
            length = max(length, min(avail, wav_duration(vo) + LEAD_SILENCE + 0.20))
        if length > avail:
            print(f"警告：{sid} 素材仅 {avail:.2f}s < 目标 {length:.2f}s")
            length = avail
        lengths[sid] = round(length, 3)
    return lengths


def concat(parts: list[Path], out: Path, work: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts), encoding="utf-8")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(lst), "-c", "copy", str(out)])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", required=True)
    ap.add_argument("--project", required=True)
    ap.add_argument("--out", default="final/movie.mp4")
    ap.add_argument("--soft-out", default="final/movie.mkv")
    ap.add_argument("--ass", default="subs/movie.ass")
    ap.add_argument("--bgm", default="music/bgm.wav")
    ap.add_argument("--no-bgm", action="store_true")
    ap.add_argument("--no-soft", action="store_true", help="只出烧录版 mp4")
    ap.add_argument("--voice", choices=("flow", "cut"), default="flow",
                    help="flow（默认）：配音顺延进后面的空白，不切句尾；"
                         "cut：旧行为，配音在镜尾硬切")
    ap.add_argument("--voice-tempo-max", type=float, default=VOICE_TEMPO_MAX,
                    help=f"顺延漂移超过 {VOICE_DRIFT}s 时允许的最大变速（1.0 = 不变速，默认 {VOICE_TEMPO_MAX}）")
    args = ap.parse_args()

    brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    proj = Path(args.project)
    clips, subs = proj / "clips", proj / "subs"
    voice, parts, music = proj / "voice", proj / "parts", proj / "music"
    parts_clean = parts / "clean"
    bgm = proj / args.bgm

    shots = brief["shots"]
    missing = [s["id"] for s in shots if not (clips / f"{s['id']}.mp4").is_file()]
    if missing:
        raise SystemExit(f"缺少片段：{missing}")

    lengths = compute_lengths(shots, clips, voice)

    total = sum(lengths.values())
    print("各镜时长：", ", ".join(f"{k}:{v:.2f}" for k, v in lengths.items()))
    print(f"总时长：{total:.2f}s")
    if brief.get("max_duration") and total > float(brief["max_duration"]) + 0.05:
        print(f"警告：超过上限 {brief['max_duration']}s，需回头砍节拍")

    # —— 配音排布（flow 模式）：一条统一音轨，句子顺延进后面的空白 ——
    flow = args.voice == "flow"
    audio: Path | None = None
    windows: dict[str, tuple[float, float]] | None = None
    if flow:
        plan, voice_end = voice_plan(shots, lengths, voice, tempo_max=args.voice_tempo_max)
        if plan:
            shifted = [p for p in plan if p["shift"] > 0.01]
            sped = [p for p in plan if p["tempo"] > 1.001]
            over = [p for p in plan if p["start"] + p["dur"] > total + 0.01]
            print(f"配音 {len(plan)} 句 · 顺延 {len(shifted)} 句（最大 "
                  f"{max(p['shift'] for p in plan):.2f}s）· 变速 {len(sped)} 句"
                  f"（最大 {max(p['tempo'] for p in plan):.2f}×）· 收在 {voice_end:.2f}s")
            if over:
                print(f"警告：{len(over)} 句仍超出片尾 {total:.2f}s（放不下）："
                      + ", ".join(f"{p['shot']}超{p['start'] + p['dur'] - total:.2f}s" for p in over))
            audio = build_audio(plan, total, voice,
                                None if (args.no_bgm or not bgm.is_file()) else bgm,
                                parts / "voice_flow.wav")
        else:
            print("没有配音文件，按静音成片")
            flow = False

    # —— 字幕窗口：跟着配音走（顺延多少，字幕顺延多少；念过镜尾就伸到念完） ——
    if flow:
        windows = sub_windows(shots, lengths, plan)
        if windows:
            held = [p["shot"] for p in plan
                    if windows[p["shot"]][1] < p["start"] + p["dur"] - 0.01]
            moved = [p["shot"] for p in plan if p["shift"] > 0.01]
            print(f"字幕 {len(windows)} 处跟随配音 · 顺延挪动 {len(moved)} 处"
                  + (f"（{', '.join(moved)}）" if moved else "")
                  + f" · 被下一句字幕截住 {len(held)} 处"
                  + (f"（{', '.join(held)}）" if held else ""))
    ass = write_ass(brief, lengths, proj / args.ass, windows=windows)
    ov = overlays_by_shot(shots, lengths, windows)

    # —— 1) 烧录版 mp4 ——
    parts.mkdir(parents=True, exist_ok=True)
    built = [build_part(s, lengths[s["id"]], clips, subs, voice, parts, burn=True,
                        voice_audio=not flow, overlays=ov[s["id"]]) for s in shots]
    merged = parts / "merged.mp4"
    concat(built, merged, parts)

    out = proj / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    if flow:
        run(["ffmpeg", "-y", "-v", "error", "-i", str(merged), "-i", str(audio),
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", str(out)])
    elif args.no_bgm or not bgm.is_file():
        run(["ffmpeg", "-y", "-v", "error", "-i", str(merged), "-c", "copy",
             "-movflags", "+faststart", str(out)])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", str(merged), "-i", str(bgm),
             "-filter_complex",
             f"[1:a]volume={BGM_GAIN},afade=t=out:st={total - 2:.2f}:d=2[m];"
             "[0:a][m]amix=inputs=2:duration=first:normalize=0[a]",
             "-map", "0:v", "-map", "[a]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", str(out)])
    print(f"成片（烧录字幕）：{out}")
    # 记下这次成片用的配音排布方式，给审计/看板判断「这份成片是不是顺延版」
    (out.parent / "voice_mode.txt").write_text(
        "flow" if flow else "cut", encoding="utf-8")

    # —— 2) 内封软字幕版 mkv ——
    if args.no_soft:
        return 0
    parts_clean.mkdir(parents=True, exist_ok=True)
    built_clean = [build_part(s, lengths[s["id"]], clips, subs, voice, parts_clean,
                              burn=False, voice_audio=not flow) for s in shots]
    merged_clean = parts_clean / "merged.mp4"
    concat(built_clean, merged_clean, parts_clean)

    soft = proj / args.soft_out
    soft.parent.mkdir(parents=True, exist_ok=True)
    if flow:
        run(["ffmpeg", "-y", "-v", "error",
             "-i", str(merged_clean), "-i", str(audio), "-i", str(ass),
             "-map", "0:v", "-map", "1:a", "-map", "2",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-c:s", "copy",
             "-metadata:s:s:0", "title=Bilingual EN/CN",
             str(soft)])
    elif args.no_bgm or not bgm.is_file():
        run(["ffmpeg", "-y", "-v", "error",
             "-i", str(merged_clean), "-i", str(ass),
             "-map", "0", "-map", "1", "-c", "copy", str(soft)])
    else:
        run(["ffmpeg", "-y", "-v", "error",
             "-i", str(merged_clean), "-i", str(bgm), "-i", str(ass),
             "-filter_complex",
             f"[1:a]volume={BGM_GAIN},afade=t=out:st={total - 2:.2f}:d=2[m];"
             "[0:a][m]amix=inputs=2:duration=first:normalize=0[a]",
             "-map", "0:v", "-map", "[a]", "-map", "2",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-c:s", "copy",
             "-metadata:s:s:0", "title=Bilingual EN/CN",
             str(soft)])
    print(f"成片（内封软字幕）：{soft}")
    return 0


if __name__ == "__main__":
    sys.exit(main())