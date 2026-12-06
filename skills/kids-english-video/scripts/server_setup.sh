#!/usr/bin/env bash
# Ubuntu 服务器上跑 G4（逐镜生视频）的一次性环境初始化。
#
# 为什么服务器只需要这些：G4 是**纯网络 I/O**——读分镜图当首帧、把请求发给内网网关、把 mp4 落盘。
# 不需要 GPU、不需要 torch/TTS、不需要字体（字幕在 G5，留在本机）。所以一台普通 Linux 机器就够。
#
# 用法（在服务器上的仓库根目录执行）:
#   bash kid-english/skills/kids-english-video/scripts/server_setup.sh
#   bash .../server_setup.sh --check      # 只体检，不装东西
#
# 凭据**不由本脚本处理**：脚本只建目录、报路径，令牌请手工放（见结尾提示）。
set -u

. "$(dirname "$0")/_lib.sh"

CHECK_ONLY=0
[ "${1:-}" = "--check" ] && CHECK_ONLY=1

resolve_root
echo "仓库根：$REPO"
echo "技能目录：$SKILL_DIR"
echo

# ---------------------------------------------------------------- 1 依赖

need_cmd() { command -v "$1" >/dev/null 2>&1; }

if [ "$CHECK_ONLY" -eq 0 ]; then
    echo "== 1/4 安装系统依赖 =="
    # 只装缺的；且必须先确认 sudo 能不能免密用 —— 否则 apt 会停下来等密码，把自动化卡死
    MISSING=""
    for c in python3 ffmpeg ffprobe curl; do need_cmd "$c" || MISSING="$MISSING $c"; done
    need_cmd python3 || MISSING="$MISSING python3-venv"
    if [ -z "$MISSING" ]; then
        echo "  ✓ 系统依赖齐备，跳过 apt"
    elif ! need_cmd apt-get; then
        warn "非 apt 系统且缺：${MISSING}，请自行安装"
    elif [ "$(id -u)" -eq 0 ]; then
        apt-get update -qq && apt-get install -y -qq $MISSING || warn "apt 安装失败：$MISSING"
    elif sudo -n true 2>/dev/null; then
        sudo apt-get update -qq && sudo apt-get install -y -qq $MISSING || warn "apt 安装失败：$MISSING"
    else
        warn "缺：${MISSING}，但没有免密 sudo。请手工执行：sudo apt-get install -y ${MISSING}"
    fi
fi

echo "== 2/4 检查依赖 =="
ok=1
for c in python3 ffmpeg ffprobe curl; do
    if need_cmd "$c"; then echo "  ✓ $c $(command -v "$c")"; else echo "  ✗ 缺 $c"; ok=0; fi
done
python3 -c 'import sys;sys.exit(0 if sys.version_info>=(3,9) else 1)' \
    && echo "  ✓ python3 $(python3 -V 2>&1 | cut -d' ' -f2)（需 ≥3.9）" \
    || { echo "  ✗ python3 版本过低（需 ≥3.9）"; ok=0; }
[ "$ok" -eq 1 ] || warn "依赖不全，先补齐再继续"

# ---------------------------------------------------------------- 3 python 环境

VENV="$REPO/kid-english/_env/.venv"
echo
echo "== 3/4 python 环境（G4 只需要 pillow + numpy）=="
if [ "$CHECK_ONLY" -eq 0 ]; then
    if [ ! -x "$VENV/bin/python" ]; then
        if python3 -c 'import venv, ensurepip' 2>/dev/null; then
            python3 -m venv "$VENV" || warn "建 venv 失败，可改用 --py 指定别的解释器"
        else
            warn "python3 缺 venv/ensurepip（Ubuntu 上装 python3-venv），venv 建不了"
        fi
    fi
    if [ -x "$VENV/bin/pip" ]; then
        "$VENV/bin/pip" install -q --upgrade pip
        "$VENV/bin/pip" install -q pillow numpy || warn "pip 装 pillow/numpy 失败"
    fi
fi
if [ -x "$VENV/bin/python" ]; then
    echo "  ✓ 主解释器：$VENV/bin/python"
    "$VENV/bin/python" -c 'import PIL, numpy; print("  ✓ pillow", PIL.__version__, "/ numpy", numpy.__version__)' 2>/dev/null \
        || warn "  ✗ 该解释器里还没有 pillow / numpy"
    echo "  （run_stage.sh 会自动优先用它，无需额外参数）"
else
    echo "  ✗ $VENV/bin/python 不存在"
fi

# ---------------------------------------------------------------- 4 网关连通性与凭据

echo
echo "== 4/4 生视频网关 =="
CFG_DIR="$HOME/.macey/asset-config"
if [ "$CHECK_ONLY" -eq 0 ]; then mkdir -p "$CFG_DIR"; chmod 700 "$CFG_DIR" 2>/dev/null || true; fi

CONF_OK=0
for f in "$CFG_DIR/kids_english_video.yaml" "$CFG_DIR/r218_video.yaml"; do
    [ -f "$f" ] && { echo "  ✓ 找到凭据文件 $f"; CONF_OK=1; }
done
[ "$CONF_OK" -eq 1 ] || echo "  ✗ 没有凭据文件（$CFG_DIR/*.yaml）"

if [ "$CONF_OK" -eq 1 ]; then
    CHKPY=python3
    [ -x "$VENV/bin/python" ] && CHKPY="$VENV/bin/python"
    GW=$("$CHKPY" - 2>/dev/null <<EOF || true
import sys
sys.path.insert(0, "$SKILL_DIR/scripts")
import api
g, u, t = api.load_config()
print(g, u, len(t))
EOF
)
    if [ -n "${GW:-}" ]; then
        set -- $GW
        BASE="$1/$2"
        echo "  网关：${BASE}（令牌长度 ${3}）"
        CODE=$(curl -sS -o /dev/null -w '%{http_code}' -m 10 "$BASE/v1/videos" 2>/dev/null)
        if [ -n "$CODE" ] && [ "$CODE" != "000" ]; then
            echo "  ✓ 可达（HTTP ${CODE}；401/404 都算通，连不上才是问题）"
            CRED_OK=1
        else
            echo "  ✗ 连不上 $BASE —— 检查网络/防火墙"
        fi
    else
        echo "  ✗ 凭据解析失败（python 报错见上）"
    fi
fi

if [ "${CRED_OK:-0}" -eq 1 ]; then
    cat <<EOF

== 就绪，直接开跑 G4 ==

服务器上：
  git pull --rebase                                    # 入库件（brief.json / character/ref.png）随 git 来
  从共享盘把本机的 tmp/pageNNN/storyboard/ 拷进来      # 分镜图是产物，走共享盘（见 kid-english/README.md §7）
  scripts/run_stage.sh --stage g4 --range 011 030 --jobs 3
跑完把 tmp/pageNNN/{clips,review} 放回共享盘，本机取回后先看 review/all_clips.png。
（产物不入 git：sync_artifacts.sh push 已停用，只剩 status / pull）
EOF
else
    cat <<EOF

== 还差凭据，先补上 ==

令牌不要进 git、不要贴在聊天里。在**本机**执行（脚本不代管密钥）：
  ssh <服务器> "mkdir -p ~/.macey/asset-config && chmod 700 ~/.macey/asset-config"
  scp ~/.macey/asset-config/r218_video.yaml <服务器>:~/.macey/asset-config/
或在服务器上直接 export：
  export MACEY_VIDEO_GATEWAY_URL=http://<网关>:<端口>
  export MACEY_VIDEO_UPSTREAM=imagery
  export MACEY_VIDEO_API_TOKEN=<令牌>
放好后复验：bash $0 --check
EOF
fi
