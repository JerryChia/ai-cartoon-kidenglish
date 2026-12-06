# G4 / G5 分机执行（服务器跑 G4，本机跑 G5）

G1–G5 的分组与交接契约见 `staged-generation.md`。本文件只讲**把 G4 与 G5 放到两台机器上跑**时的
分工、同步方式与边界纪律。

---

## 1. 为什么这样分

| | G4 视频片段 | G5 字幕/配音/配乐/合成 |
|:---|:---|:---|
| 依赖 | 网关可达 + `brief.json` + `storyboard/` | 本机 TTS 模型（torch/F5）、本机字体、ffmpeg |
| 计算 | **纯网络 I/O**（等网关出片） | 本机 CPU/GPU + 大模型加载 |
| 是否要 GPU | **不要** | 不要，但吃内存与磁盘 |
| 耗时 | 小时级（单段 2–10 分钟） | 分钟级 |
| 适合的机器 | **常开的服务器**（本地电脑会关机/合盖就断） | 本机（TTS 资产与字体都在这里） |

结论：**G4 搬去服务器**（关机不停跑），**G5 留在本机**。G4 不需要 GPU，一台普通 Linux 机器即可。

```
                    ┌──────────────── 服务器（常开）────────────────┐
 本机 G1–G3 ──共享盘─▶  run_stage.sh --stage g4                       │
 [W] poster/script/     gen_clips.py ×3 组并行 + 补漏 + review_clips   │
 [W] brief/ref.png      └──── 共享盘：clips/ + review/ ─────────┐      │
 [T] storyboard/                                                │      │
                                                                ▼
 本机 G5 ◀─共享盘─ 用户看 [T]/review/all_clips.png 确认 ──┐
 make_subs / make_music / synth_f5 / build_video          │
 └── G5 之后不跨机（成片留在本机 [T]/final/）─────────────┘
```

`[W]` = `<分类>/work/pageNNN/`（入库件，跟 git 走），`[T]` = `<分类>/tmp/pageNNN/`（产物，只走共享盘）。

---

## 2. 交接契约（唯一过界的东西是文件）

| 方向 | 阶段 | 文件集 | 谁产 | 谁消 |
|:---|:--:|:---|:---|:---|
| 本机 → 服务器 | `inputs` | `[W]` `brief.json`、`character/ref.png`（**随 git 走**）+ `[T]` `storyboard/*.png`（走共享盘） | G1–G3（本机） | G4 的前置条件 |
| 服务器 → 本机 | `g4` | `[T]` `clips/shotNN.mp4`、`review/all_clips.png` | G4（服务器） | G5 的前置条件 |
| 本机 → 归档 | `g5` | `[T]` `subs/`、`music/`、`voice/`、`final/` | G5（本机） | 人（发行/归档） |

**通道分两种，别混**：

* **入库件走 git**：`brief.json` / `script*.md` / `pageNNN.png` / `character/ref.png` / `storyboard/qa.json`
  本来就在库里，服务器 `git pull` 就有，不需要另搬。
* **产物走共享盘**（`KIDS_VIDEO_SHARE_ROOT`，契约见 `kid-english/README.md` §7）：
  目录约定 `<share>/kid-english/<分类>/pageNNN/{character,storyboard,clips}/`；`parts/` 永不上共享盘。

> ⚠️ **2026-10-19 起产物不再入 git**（全部落在 `<分类>/tmp/`，被 `.gitignore` 整目录排除），
> 所以 `sync_artifacts.sh push` 已停用（只留 `status` / `pull`）。
> 共享盘版的搬运脚本 + `manifest.json` 校验**还没实现**（`KIDS_VIDEO_SHARE_ROOT` 取值也待定）——
> 这是当前分机流程唯一的缺口，见 `kid-english/README.md` §11.2。

**前置条件由脚本自己把关，不靠人记**：
- G4 开工前查 `[T]/storyboard/shotNN.png` 数量 == 镜头数，不足直接报错。
- G5 开工前查 `[T]/clips/shotNN.mp4` 数量 == 镜头数，不足直接跳过该页（半截成片比没有成片更糟），
  确实要强行合成才加 `--force-g5`。

---

## 3. 服务器侧（一次性 + 每次）

### 3.1 一次性准备

```bash
git clone <git 服务器>:<仓库>.git <目录> && cd <目录>
bash kid-english/skills/kids-english-video/scripts/server_setup.sh
```

`server_setup.sh` 做三件事：装 `ffmpeg / python3-venv / curl`、在 `<repo>/kid-english/_env/.venv` 建好
pillow+numpy 环境（`run_stage.sh` 会自动优先用它）、体检网关连通性。
**它不碰令牌**——凭据手工放（见脚本结尾提示），因为令牌不该出现在脚本、日志或 git 里。

**克隆后必须先过 LFS**：`git lfs install && git lfs pull`。`*.mp4` / `*.mkv` 走 Git LFS，
不过这一步拿到的只是 ≈130 B 的指针文件（"片段明明在库里却只有 130 字节"就是这个原因）；
服务器还要装 `git-lfs`（`apt install git-lfs`）。详见 `kid-english/README.md` §6.2。

服务器还需要放行到生视频网关的出站；共享盘要挂上（`KIDS_VIDEO_SHARE_ROOT`）。

### 3.2 每次跑

```bash
# 1) 拿到入库件（brief.json / character/ref.png / storyboard/qa.json —— 随 git 来）
git -C <repo> pull --rebase

# 2) 从共享盘取本机产出的分镜图 → <repo>/kid-english/<分类>/tmp/pageNNN/storyboard/
#    （共享盘搬运脚本待实现；在此之前用文件管理器/挂载点手工拷）

# 3) 跑 G4（3 组并行 + 自动补漏 + 抽帧复查板）
scripts/run_stage.sh --stage g4 --range 011 030 --jobs 3

# 4) 把 <分类>/tmp/pageNNN/{clips,review} 拷回共享盘
```

- 幂等：中断后**重跑同一条命令**即可续跑，已存在且 >100KB 的片段会跳过；**不要删目录重来**。
  所以如果某页的 `clips/` 已经从共享盘拷过来，这条命令会全部"跳过"——这本身就是一次环境自检。
- 单镜补漏：`run_stage.sh --stage g4 --pages page011 --only shot07,shot12`，
  或直接 `gen_clips.py --brief <W>/brief.json --out <T>/clips --only shot07,shot12`。
- 整页重做：`run_stage.sh --stage g4 --pages page011 --force`（覆盖已有片段）。
- 并行只开 2–3 路（`--jobs 3`），网关会排队，开更多更慢（`pitfalls.md` #6）。
- 日志在 `<分类>/tmp/_batch_log/`（不入库，也不跨机）。

---

## 4. 本机侧

```bash
# 1) G1–G3 产物：入库件直接 commit（brief/剧本/ref.png/qa.json），
#    分镜图这类产物拷到共享盘 <share>/kid-english/<分类>/pageNNN/storyboard/

# 2) 等服务器跑完 G4，从共享盘取回 clips/ → <分类>/tmp/pageNNN/clips/

# 3) 【不可省的检查点】看 <分类>/tmp/pageNNN/review/all_clips.png，给用户确认
#    这一步是批量模式唯一不能跳的检查点：片段错了，G5 的字幕/配音/时间轴全部白做

# 4) 跑 G5（字幕 → 配乐 → 配音 → 合成），产物落 tmp/，成片留本机
scripts/run_stage.sh --stage g5 --range 011 030
```

G5 的细节（TTS 引擎、时长约束、字幕双产物）见 `SKILL.md` §6–7 与 `tts-voice.md`。
`run_stage.sh` 对 G5 会额外做两件事：成片时长 > 59.5s 时打警告（**停下问用户，不要自行压缩**）；
配音固定用本系列基准参考音 `tts/ref/clone/ref_ant.wav`（speed 0.90），换音色要先问用户。

---

## 5. 边界纪律

1. **同一页的同一阶段不要两台机器同时跑**。共享盘只在阶段之间传文件，不解决并发写同一批产物。
2. **令牌只在本机的 `~/.macey/asset-config/*.yaml`**（`chmod 700` 目录）。服务器上放一份，永远不进 git。
3. **TTS 与字体不回服务器**：它们属于 G5，搬过去只会把本机的环境问题复制成两套。
4. **`parts/` 永不跨机**（约 80MB/页）：它是 `clips + subs + voice` 的中间拼装结果，本机秒级可重算。
   要归档的是 `final/`（约 40MB/页），而且它不跨机（G5 在本机）。
5. **只搬本阶段列出的路径**，别整目录 `cp -r` 把 `parts/`、`_prev/` 一起带上。
6. **入库件照常 commit**（`brief.json` / `character/ref.png` / `storyboard/qa.json` 等），
   产物一律不 commit —— 新库 `.gitignore` 已用 `kid-english/*/tmp/` 整目录封住，
   别用 `git add -f` 把它撬开（旧库那种 `git add -f` + `.git/info/exclude` 的写法已经废弃）。

**体积预期**：单页 `storyboard/` ≈ 34MB、`clips/` ≈ 24MB、`final/` ≈ 40MB。
一批 20 页 ≈ inputs 760MB + clips 480MB 的**共享盘**流量（不再进 git，仓库体积不会因此膨胀）。

---

## 6. 排错

| 现象 | 原因 / 处理 |
|:---|:---|
| `run_stage.sh` 报"分镜图不足" | 服务器上还没有 `tmp/pageNNN/storyboard/` → 从共享盘拷过去（入库件靠 `git pull`） |
| 报"片段不足 N/M" 就跳过 G5 | 正常护栏。确认服务器 G4 跑完并把 `clips/` 放回共享盘、本机已取回；缺哪几镜按日志里的 `--only` 补 |
| 网关连不上（HTTP 000） | 服务器出站被挡 / 网关地址变了。`server_setup.sh --check` 复验；上游整体故障时任务会只进 `queued`，看 `tmp/_batch_log/*.clips.*.log` |
| 共享盘没挂上 | 脚本/搬运前先 `ls $KIDS_VIDEO_SHARE_ROOT` 自检；契约要求"挂载点不存在就明确报错"，别静默丢产物 |
| 看板图片全裂 | 看板要按**分类目录**打开（静态服务根 = `<分类>/`），它引用 `work/...` 与 `tmp/...`；写 `../` 会 404（`pitfalls.md` #24） |

---

## 7. 单机跑法（不拆分时）

同一套脚本，`--stage all` 就是原来的单机批处理：

```bash
scripts/run_stage.sh --stage all --range 003 010 --jobs 3
```

不拆分时既不需要共享盘也不需要 `sync_artifacts.sh`：入库件 commit，产物留在本机 `<分类>/tmp/`。
