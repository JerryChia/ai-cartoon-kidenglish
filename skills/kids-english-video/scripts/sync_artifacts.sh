#!/usr/bin/env bash
# 分机（本机 G1–G3/G5 ↔ 服务器 G4）的协作入口。
#
# ⚠️ 2026-10-19 起产物不再入 git（见 kid-english/README.md §5：入库件在 <分类>/work/，
#    产物在 <分类>/tmp/），所以「用 git 传产物」的 push 已停用 —— 见 cmd_push() 的提示。
#    分机交接改走共享盘（§7），push/pull 的共享盘版本待实现。
#
# 用法:
#   sync_artifacts.sh status                # 本地 vs 远端差异 + 各页 G1–G5 完成度
#   sync_artifacts.sh pull                  # 只拉代码/入库件的更新（--rebase --autostash）
#
# 阶段 ↔ 文件集（供后续共享盘实现复用；产物一律从 tmp 根取）:
#   inputs  G1–G3：[work] poster / script*.md / brief.json / character/ref.png
#                  [tmp] character/{turnaround,expressions}.png / storyboard/
#           → 服务器跑 G4 的**输入**
#   g4      G4 产物：[tmp] clips/ / review/        → 本机跑 G5 的**输入**
#   g5      G5 产物：[tmp] subs/ / music/ / voice/ / final/（parts/ 可重算，默认不传）
#
# 安全约定:
#   * 只动本脚本列出的路径，不碰别的脏文件
#   * 只做 fast-forward：push 前先 `pull --rebase`，绝不 force
set -u

. "$(dirname "$0")/_lib.sh"

CMD="${1:-}"
[ $# -gt 0 ] && shift

STAGE=""
PAGES_RAW=()
RANGE_FROM=""
RANGE_TO=""
ROOT="${ROOT:-}"
TMP="${TMP:-}"
WITH_PARTS=0
NO_PUSH=0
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
        --with-parts) WITH_PARTS=1; shift ;;
        --no-push) NO_PUSH=1; shift ;;
        --dry-run) DRY=1; shift ;;
        -h|--help) usage 0 ;;
        *) die "未知参数：${1}（--help 看用法）" ;;
    esac
done

# ---------------------------------------------------------------- 文件集定义

# 每页的路径清单：W = work 根下的页目录（入库件），T = tmp 根下的同名页目录（产物）。
stage_paths() {
    local stage="$1" W="$2" T="$3"
    case "$stage" in
        inputs)
            printf '%s\n' "$W/$(basename "$W").png" "$W/script.md" "$W/script_v2.md" \
                          "$W/brief.json" "$W/character/ref.png" "$W/storyboard/qa.json" \
                          "$T/character/turnaround.png" "$T/character/expressions.png" "$T/storyboard"
            ;;
        g4) printf '%s\n' "$T/clips" "$T/review" ;;
        g5)
            printf '%s\n' "$T/subs" "$T/music" "$T/voice" "$T/final"
            [ "$WITH_PARTS" -eq 1 ] && printf '%s\n' "$T/parts"
            ;;
        *) die "未知 --stage：${stage}（可选 inputs / g4 / g5）" ;;
    esac
}

# 把 stage_paths 的路径展开成具体文件；**排除规则也只有这一份**（共享盘实现会复用它）。
# 不用 git 的 `:(exclude)` pathspec —— 实测本机 git 2.54 只要传了 exclude 就一个文件都不暂存
# （`git add -f -- <文件> ':(exclude)zzz'` 暂存 0 个且不报错），静默出错比报错更难查。
expand_paths() {
    local path
    for path in "$@"; do
        if [ -d "$path" ]; then
            find "$path" -type f \
                ! -path '*/_prev/*' \
                ! -path '*/__pycache__/*' \
                ! -name '.DS_Store' \
                ! -name '*.pyc' \
                -print
        elif [ -f "$path" ]; then
            printf '%s\n' "$path"
        fi
    done
}

# ---------------------------------------------------------------- 子命令

gitc() { git -C "$REPO" "$@"; }

cmd_status() {
    echo "== 仓库 $REPO =="
    gitc fetch -q 2>/dev/null || warn "git fetch 失败（服务器不可达？）"
    gitc status -sb | head -1
    echo
    echo "== 各页 G1–G5 完成度 =="
    "$PY" "$SKILL_DIR/scripts/status.py" --root "$ROOT" --tmp "$TMPROOT"
}

cmd_pull() {
    echo "== 拉取远端产物 =="
    gitc pull --rebase --autostash || die "git pull 失败（有本地冲突？先手工处理）"
    gitc log --oneline -3
}

cmd_push() {
    cat >&2 <<'EOF'
push 已停用：产物不再入 git。

  * 入库件（brief.json / 剧本 / 海报 / character/ref.png / storyboard/qa.json）在 <分类>/work/，
    它们本来就跟代码一起在 git 里，不需要再 push。
  * 产物（storyboard 图 / clips / subs / voice / music / final）在 <分类>/tmp/，已被 .gitignore 整目录排除。
  * 分机交接（本机 ↔ 服务器 G4）改走共享盘，见 kid-english/README.md §7；
    共享盘版本的 push/pull 还没实现（KIDS_VIDEO_SHARE_ROOT 取值待定）。

现在能用的：sync_artifacts.sh status / pull（代码与入库件的同步）。
EOF
    exit 1
}

# ---------------------------------------------------------------- 入口

case "$CMD" in
    status) resolve_root; [ -n "$TMP" ] && TMPROOT="$TMP"; detect_py; cmd_status ;;
    pull)   resolve_root; detect_py; cmd_pull ;;
    push)   cmd_push ;;
    ""|-h|--help) usage 0 ;;
    *) usage 1 ;;
esac
