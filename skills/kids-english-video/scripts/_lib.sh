# shellcheck shell=bash
# run_stage.sh / sync_artifacts.sh 共用：路径解析、页名归一化、解释器探测。
# 不要单独执行；在脚本里用 `. "$(dirname "$0")/_lib.sh"` 载入。
# 注意：为兼容 macOS 自带的 bash 3.2，本文件不用关联数组等 bash4 语法。

SKILL_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)

die() { echo "错误：$*" >&2; exit 2; }
warn() { echo "警告：$*" >&2; }

# 页名归一化：11 / page11 / page011 → page011
norm_page() {
    case "$1" in
        "") die "页名为空" ;;
        page*) printf '%s\n' "$1" ;;
        *[!0-9]*) printf 'page%s\n' "$1" ;;
        *) printf 'page%03d\n' "$((10#$1))" ;;
    esac
}

# 由 PAGES_RAW（用户给的 --pages）与 RANGE_FROM/RANGE_TO 生成 PAGES_OUT
expand_pages() {
    PAGES_OUT=()
    if [ -n "${RANGE_FROM:-}" ]; then
        [ -n "${RANGE_TO:-}" ] || die "--range 需要两个参数：起 止"
        local i
        for i in $(seq "$((10#$RANGE_FROM))" "$((10#$RANGE_TO))"); do
            PAGES_OUT+=("$(printf 'page%03d' "$i")")
        done
    fi
    local p
    for p in ${PAGES_RAW[@]+"${PAGES_RAW[@]}"}; do
        PAGES_OUT+=("$(norm_page "$p")")
    done
    [ ${#PAGES_OUT[@]} -gt 0 ] || die "没有指定要处理的页：用 --pages page011 ... 或 --range 011 030"
}

# 解析 work 根目录 → ROOT / REPO
# 布局：<repo>/kid-english/<分类>/work；技能在 <repo>/kid-english/skills/kids-english-video
resolve_root() {
    local base hits n
    base=$(cd "$SKILL_DIR/../.." && pwd)          # = <repo>/kid-english
    if [ -z "${ROOT:-}" ]; then
        if [ -n "${KIDS_VIDEO_PAGES_ROOT:-}" ]; then
            ROOT="$KIDS_VIDEO_PAGES_ROOT"
            echo "work 根（来自环境变量 KIDS_VIDEO_PAGES_ROOT）：$ROOT"
        elif [ -n "${KIDS_VIDEO_SERIES:-}" ] && [ -d "$base/$KIDS_VIDEO_SERIES/work" ]; then
            ROOT=$(cd "$base/$KIDS_VIDEO_SERIES/work" && pwd)
            echo "work 根（分类 ${KIDS_VIDEO_SERIES}）：${ROOT}"
        else
            hits=$(ls -d "$base"/*/work 2>/dev/null)
            n=$(ls -d "$base"/*/work 2>/dev/null | wc -l | tr -d ' ')
            if [ "${n:-0}" = "1" ]; then
                ROOT=$(cd "$hits" && pwd)
                echo "work 根（按分类目录唯一推断）：$ROOT"
            elif [ "${n:-0}" = "0" ]; then
                die "找不到任何分类的 work 目录：用 --root <分类>/work 或设 KIDS_VIDEO_PAGES_ROOT"
            else
                printf '检测到多个分类的 work 目录：\n%s\n' "$hits" >&2
                die "有多个分类，必须指定：--root <分类>/work 或 KIDS_VIDEO_SERIES=<分类>"
            fi
        fi
    fi
    [ -d "$ROOT" ] || die "work 根不存在：$ROOT"
    # 产物根（不入库）：统一在 <kid-english>/tmp/<系列>/（存在即用），否则退回老布局 <分类>/tmp/
    # 入库件在 work/，产物在 tmp/（见 kid-english/README.md §5）
    if [ -z "${KIDS_VIDEO_TMP_ROOT:-}" ]; then
        local _series _unified
        _series=$(basename "$(dirname "$ROOT")")
        [ "$(basename "$ROOT")" = "work" ] || _series=$(basename "$ROOT")
        _unified=$(cd "$ROOT/../.." 2>/dev/null && pwd)/tmp/$_series
        if [ -d "$_unified" ]; then
            TMPROOT="$_unified"
        else
            TMPROOT="$(cd "$ROOT/.." && pwd)/tmp"
        fi
    else
        TMPROOT="$KIDS_VIDEO_TMP_ROOT"
    fi
    # 仓库根优先问 git（与目录布局无关），不在 git 仓库里再退回按层级推断
    REPO=$(git -C "$ROOT" rev-parse --show-toplevel 2>/dev/null) \
        || REPO=$(cd "$ROOT/../../.." && pwd)
    [ -n "$REPO" ] && [ -d "$REPO" ] || die "无法确定仓库根（work 不在 git 仓库里？）"
}

# 页的产物目录（不入库）：<分类>/tmp/pageNNN
tmp_of() { printf '%s\n' "$TMPROOT/$1"; }

# 探测主解释器（G4/G5 通用）→ PY
detect_py() {
    if [ -z "${PY:-}" ]; then
        local c
        for c in "$REPO/kid-english/_env/.venv/bin/python" "$REPO/.venv/bin/python" python3 python; do
            if [ -x "$c" ] || command -v "$c" >/dev/null 2>&1; then PY="$c"; break; fi
        done
    fi
    [ -n "${PY:-}" ] || die "找不到 python 解释器，用 --py 指定"
}

# 某项目 brief.json 里的镜头数
want_shots() {
    "$PY" -c "import json,sys;print(len(json.load(open(sys.argv[1]))['shots']))" "$1"
}

# 某项目 brief.json 里的镜头时长之和（取整）
brief_seconds() {
    "$PY" -c "import json,sys;print(round(sum(float(s['duration']) for s in json.load(open(sys.argv[1]))['shots'])))" "$1"
}

# 计数：count_files <目录> <模式>
count_files() {
    local n
    n=$(ls "$1"/$2 2>/dev/null | wc -l | tr -d ' ')
    printf '%s' "${n:-0}"
}
