#!/usr/bin/env bash
# 分阶段批量执行：G4（视频片段） / G5（字幕·配音·配乐·合成） / all。
#
# 目录约定：入库件（brief.json / 剧本 / 海报 / character/ref.png / storyboard/qa.json）在 <work 根>/pageNNN/；
# 产物（storyboard 图 / clips / parts / subs / voice / music / review / final）在 <tmp 根>/pageNNN/。
# 见 kid-english/README.md §5。
#
# 为什么拆开跑：G4 只依赖「网关 + brief.json + 分镜图」，是纯网络 I/O，不需要 GPU、不需要 TTS
# 环境，适合放到常开的服务器上跑；G5 依赖本机的 TTS 模型与字体，留在本机。两个阶段之间只靠
# git 传文件（见 references/split-g4-g5.md 与 scripts/sync_artifacts.sh）。
#
# 用法:
#   run_stage.sh --stage g4  --pages page011 page012
#   run_stage.sh --stage g5  --pages page011 page012
#   run_stage.sh --stage all --range 011 030
#   run_stage.sh --stage g4  --range 011 030               # 产物落 tmp/（不入库；跨机走共享盘）
#
# 选项:
#   --stage g4|g5|all    必填
#   --pages <名...>      页目录名，可写 page011 / 11 两种形式，可多个
#   --range <起> <止>    数字区间，等价于 page011 ... page030
#   --root <目录>        work 根目录（入库件所在）；缺省读 ${KIDS_VIDEO_PAGES_ROOT}，再缺省按分类目录推断
#   --tmp <目录>         产物根目录（不入库）；缺省 <work 根>/../tmp，可用 $KIDS_VIDEO_TMP_ROOT 覆盖
#   --jobs <N>           G4 并行组数，默认 3（网关会排队，别开更多）
#   --py <解释器>        主 python；缺省自动探测 <repo>/kid-english/_env/.venv/bin/python
#   --tts-py <解释器>    TTS 的 python（仅 G5）；缺省 <tts 根>/f5-venv/bin/python
#   --tts-root <目录>    TTS 工程根（仅 G5）；缺省 <repo>/kid-english/_env/tts，可用 $KIDS_VIDEO_TTS_ROOT 覆盖
#   --tts-device <设备>  透传给 synth_f5.py（mps/cuda/cpu），缺省用脚本默认
#   --tts-retries <N>    每句配音的换种子重试次数（默认 4）；调小更快，但句子更容易超镜长
#   --log <目录>         日志目录，默认 <tmp>/_batch_log
#   --force-g5           片段不齐也强行合成（默认会跳过该页，避免出半截成片）
#   --force              透传给 gen_clips.py：已存在的片段也重新生成（G4 重做用）
#   --only <镜次>        透传给 gen_clips.py：只做这几镜，如 shot07,shot12（G4 补漏用）
#   --strict-motion      透传给 gen_clips.py：motion 含中文/日文/韩文时直接中止（缺省只警告）
#   --dry-run            只打印计划不执行
#
# 幂等：所有生成脚本都跳过已存在的产物。中断后重跑同一条命令即可续跑，不要删目录重来。
set -u

. "$(dirname "$0")/_lib.sh"

STAGE=""
PAGES_RAW=()
RANGE_FROM=""
RANGE_TO=""
ROOT="${ROOT:-}"
TMP="${TMP:-}"
JOBS=3
PY="${PY:-}"
TTSPY=""
TTSROOT="${KIDS_VIDEO_TTS_ROOT:-}"
TTS_DEVICE=""
TTS_RETRIES=4
LOG=""
FORCE_G5=0
FORCE=0
ONLY=""
STRICT_MOTION=0
DRY=0

usage() {
    awk 'NR>1 && /^#/ {sub(/^# ?/,""); print; next} NR>1 {exit}' "$0"
    exit "${1:-0}"
}

while [ $# -gt 0 ]; do
    case "$1" in
        --stage) STAGE="${2:-}"; shift 2 ;;
        --pages) shift; while [ $# -gt 0 ] && [ "${1#--}" = "$1" ]; do PAGES_RAW+=("$1"); shift; done ;;
        --range) RANGE_FROM="${2:-}"; RANGE_TO="${3:-}"; shift 3 ;;
        --root) ROOT="${2:-}"; shift 2 ;;
        --tmp) TMP="${2:-}"; shift 2 ;;
        --jobs) JOBS="${2:-}"; shift 2 ;;
        --py) PY="${2:-}"; shift 2 ;;
        --tts-py) TTSPY="${2:-}"; shift 2 ;;
        --tts-root) TTSROOT="${2:-}"; shift 2 ;;
        --tts-device) TTS_DEVICE="${2:-}"; shift 2 ;;
        --tts-retries) TTS_RETRIES="${2:-}"; shift 2 ;;
        --log) LOG="${2:-}"; shift 2 ;;
        --force-g5) FORCE_G5=1; shift ;;
        --force) FORCE=1; shift ;;
        --only) ONLY="${2:-}"; shift 2 ;;
        --strict-motion) STRICT_MOTION=1; shift ;;
        --dry-run) DRY=1; shift ;;
        -h|--help) usage 0 ;;
        *) die "未知参数：${1}（--help 看用法）" ;;
    esac
done

case "$STAGE" in g4|g5|all) ;; "") die "必须指定 --stage g4|g5|all" ;; *) die "未知 --stage：$STAGE" ;; esac

expand_pages
resolve_root
[ -n "$TMP" ] && TMPROOT="$TMP"
detect_py
[ -n "$LOG" ] || LOG="$TMPROOT/_batch_log"
[ -n "$TTSROOT" ] || TTSROOT="$REPO/kid-english/_env/tts"
[ -z "$TTSPY" ] && { [ -x "$TTSROOT/f5-venv/bin/python" ] && TTSPY="$TTSROOT/f5-venv/bin/python" || TTSPY="$PY"; }

# ---------------------------------------------------------------- G4

# 前置条件：brief.json + 与镜头数等量的 storyboard/shotNN.png
# （服务器上跑 G4 时：brief.json 随 git 来，storyboard 图从共享盘拷进 tmp/，见 README §7）
g4_precheck() {
    local p="$1" W="$2" T="$3" want have
    [ -f "$W/brief.json" ] || { echo "  ✗ $p 缺 brief.json"; return 1; }
    want=$(want_shots "$W/brief.json") || { echo "  ✗ $p brief.json 解析失败"; return 1; }
    have=$(count_files "$T/storyboard" 'shot*.png')
    if [ "$have" -lt "$want" ]; then
        echo "  ✗ $p 分镜图不足 $have/$want —— 先在本机执行："
        echo "      把本机的 tmp/$p/storyboard/ 拷到服务器（共享盘，见 kid-english/README.md §7）"
        return 1
    fi
    return 0
}

g4_run() {
    local p="$1" W="$2" T="$3" want got missing i
    g4_precheck "$p" "$W" "$T" || return 1
    want=$(want_shots "$W/brief.json")

    if [ "$DRY" -eq 1 ]; then
        echo "  [dry-run] gen_clips x$JOBS 组并行 + 补漏 → $T/clips"
        echo "  [dry-run] review_clips → $T/review/all_clips.png"
        return 0
    fi

    mkdir -p "$T/clips" "$T/review"
    local extra=()
    [ "$FORCE" -eq 1 ] && extra+=(--force)
    [ -n "$ONLY" ] && extra+=(--only "$ONLY")
    [ "$STRICT_MOTION" -eq 1 ] && extra+=(--strict-motion)
    for i in $(seq 1 "$JOBS"); do
        "$PY" "$SKILL_DIR/scripts/gen_clips.py" --brief "$W/brief.json" --out "$T/clips" \
            --group "$i/$JOBS" ${extra[@]+"${extra[@]}"} > "$LOG/$p.clips.$i.log" 2>&1 &
    done
    wait
    # 补漏：串行再跑一遍，已存在且 >100KB 的会自动跳过。
    # 注意不要带 --force：组并行已经重出过了，补漏只负责把失败的镜补齐，
    # 否则整页会被串行重出第二遍（白等一倍时间，还会换掉刚生成的画面）。
    local fextra=()
    [ -n "$ONLY" ] && fextra+=(--only "$ONLY")
    [ "$STRICT_MOTION" -eq 1 ] && fextra+=(--strict-motion)
    "$PY" "$SKILL_DIR/scripts/gen_clips.py" --brief "$W/brief.json" --out "$T/clips" \
        ${fextra[@]+"${fextra[@]}"} >> "$LOG/$p.clips.fill.log" 2>&1

    got=$(count_files "$T/clips" 'shot*.mp4')
    if [ "$got" -lt "$want" ]; then
        missing=$("$PY" - "$W" "$T" <<'EOF'
import json, sys, pathlib
W, T = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
brief = json.load(open(W / "brief.json"))
print(",".join(s["id"] for s in brief["shots"]
               if not (T / "clips" / f'{s["id"]}.mp4').is_file()))
EOF
)
        echo "  ✗ $p 片段 $got/${want}，缺：${missing:-?}（看 $LOG/$p.clips.*.log，补漏：gen_clips.py --only ${missing}）"
    else
        echo "  ✓ $p 片段 $got/$want"
    fi

    # 抽帧复查板：只在"没有"或"比片段旧"时重建。
    # 分机执行时这条很关键——服务器上片段全部跳过时若还重画一遍板子，会平白产生
    # 一个二进制 diff（而且 Linux 上标签字体是回退的，观感还不如本机那版）。
    local stale=1
    if [ -f "$T/review/all_clips.png" ]; then
        stale=0
        [ -n "$(find "$T/clips" -name 'shot*.mp4' -newer "$T/review/all_clips.png" -print -quit)" ] && stale=1
    fi
    if [ "$stale" -eq 0 ] && [ "$FORCE" -eq 0 ]; then
        echo "  ✓ $p 复查板未过期，跳过（$T/review/all_clips.png）"
    else
        "$PY" "$SKILL_DIR/scripts/review_clips.py" --clips "$T/clips" \
            --out "$T/review/all_clips.png" > "$LOG/$p.review.log" 2>&1 \
            || { echo "  ✗ $p 抽帧复查板生成失败（$LOG/$p.review.log）"; return 1; }
        echo "  ✓ $p 复查板 $T/review/all_clips.png"
    fi

    [ "$got" -ge "$want" ] || return 1
    return 0
}

# ---------------------------------------------------------------- G5

g5_run() {
    local p="$1" W="$2" T="$3" want got secs dur f V
    [ -f "$W/brief.json" ] || { echo "  ✗ $p 缺 brief.json"; return 1; }
    want=$(want_shots "$W/brief.json")

    # 片段不齐就不合成：半截成片比没有成片更糟
    got=$(count_files "$T/clips" 'shot*.mp4')
    if [ "$got" -lt "$want" ] && [ "$FORCE_G5" -eq 0 ]; then
        echo "  ✗ $p 片段不足 $got/$want —— clips 是产物（$T/clips），先从服务器取回（见 README §7 共享盘交接）"
        return 1
    fi

    if [ "$DRY" -eq 1 ]; then
        echo "  [dry-run] make_subs → $T/subs"
        echo "  [dry-run] make_music → $T/music/bgm.wav"
        echo "  [dry-run] synth_f5（${TTSPY}）→ $TTSROOT/out/f5/${p}_ant_slow → $T/voice/shotNN.wav"
        echo "  [dry-run] build_video → $T/final/movie.mp4 + movie.mkv"
        return 0
    fi

    "$PY" "$SKILL_DIR/scripts/make_subs.py" --brief "$W/brief.json" --out "$T/subs" \
        > "$LOG/$p.subs.log" 2>&1 || { echo "  ✗ $p 字幕失败（$LOG/$p.subs.log）"; return 1; }

    secs=$(brief_seconds "$W/brief.json")
    mkdir -p "$T/music"
    "$PY" "$SKILL_DIR/scripts/make_music.py" --seconds "$secs" --out "$T/music/bgm.wav" \
        > "$LOG/$p.music.log" 2>&1 || { echo "  ✗ $p 配乐失败（$LOG/$p.music.log）"; return 1; }

    # 配音：F5 克隆，音色沿用本系列基准参考音（ref_ant）
    V="$TTSROOT/out/f5/${p}_ant_slow"
    if [ ! -f "$TTSROOT/ref/clone/ref_ant.wav" ]; then
        echo "  ✗ $p 找不到参考音 $TTSROOT/ref/clone/ref_ant.wav（--tts-root 指错了？）"
        return 1
    fi
    local dev=()
    [ -n "$TTS_DEVICE" ] && dev=(--device "$TTS_DEVICE")
    "$TTSPY" "$TTSROOT/scripts/synth_f5.py" --brief "$W/brief.json" \
        --ref "$TTSROOT/ref/clone/ref_ant.wav" --ref-txt "$TTSROOT/ref/clone/ref_ant.txt" \
        --out "$V" --speed 0.90 --fit --retries "$TTS_RETRIES" ${dev[@]+"${dev[@]}"} \
        > "$LOG/$p.tts.log" 2>&1 || { echo "  ✗ $p 配音失败（$LOG/$p.tts.log）"; return 1; }

    mkdir -p "$T/voice"
    find "$T/voice" -maxdepth 1 -name 'shot*.wav' -delete
    for f in "$V"/*.wav; do
        [ -e "$f" ] || continue
        cp "$f" "$T/voice/shot$(basename "$f")"
    done
    echo "  ✓ $p 配音 $(count_files "$T/voice" 'shot*.wav') 条"

    "$PY" "$SKILL_DIR/scripts/build_video.py" --brief "$W/brief.json" --project "$T" \
        > "$LOG/$p.build.log" 2>&1 || { echo "  ✗ $p 合成失败（$LOG/$p.build.log）"; return 1; }

    dur=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$T/final/movie.mp4" 2>/dev/null)
    echo "  ✓ $p 成片 $(ls -1 "$T/final" 2>/dev/null | tr '\n' ' ')时长=${dur}s"
    # 时长护栏：逼近上限就停下问用户，别自己砍
    awk -v d="${dur:-0}" 'BEGIN{exit !(d>59.5)}' && \
        echo "  ⚠ $p 成片 ${dur}s 逼近 60s 上限 —— 停下来问用户，不要自行压缩"
    return 0
}

# ---------------------------------------------------------------- 主流程

echo "==== run_stage stage=$STAGE pages=${PAGES_OUT[*]} jobs=$JOBS $(date '+%F %T') ===="
echo "     技能: $SKILL_DIR"
echo "     主解释器: $PY"
[ "$STAGE" = "all" ] || [ "$STAGE" = "g5" ] && echo "     TTS: $TTSPY (root=$TTSROOT)"

mkdir -p "$LOG"
OK=()
BAD=()
for p in "${PAGES_OUT[@]}"; do
    W="$ROOT/$p"          # 入库件（brief / 剧本 / 海报 / character/ref.png / storyboard/qa.json）
    T="$TMPROOT/$p"       # 产物（storyboard 图 / clips / parts / subs / voice / music / review / final）
    if [ ! -d "$W" ]; then echo "==== $p 跳过：目录不存在 $W ===="; BAD+=("$p(无目录)"); continue; fi
    echo ""
    echo "==== $p 开始 $(date '+%F %T') ===="
    rc=0
    case "$STAGE" in
        g4)  g4_run "$p" "$W" "$T" || rc=1 ;;
        g5)  g5_run "$p" "$W" "$T" || rc=1 ;;
        all) g4_run "$p" "$W" "$T" && g5_run "$p" "$W" "$T" || rc=1 ;;
    esac
    if [ "$rc" -eq 0 ]; then OK+=("$p"); else BAD+=("$p"); fi
    echo "==== $p 结束 $(date '+%F %T') rc=$rc ===="
done

echo ""
echo "==== 汇总 $(date '+%F %T') ===="
echo "成功 ${#OK[@]}：${OK[*]:-无}"
echo "失败 ${#BAD[@]}：${BAD[*]:-无}"

if [ "$DRY" -eq 0 ]; then
    "$PY" "$SKILL_DIR/scripts/status.py" --root "$ROOT" --tmp "$TMPROOT" > "$LOG/_status.txt" 2>&1 || true
    echo "（各页完成度已写入 $LOG/_status.txt）"
fi

[ ${#BAD[@]} -eq 0 ] || exit 1
exit 0
