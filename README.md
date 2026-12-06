# ai-cartoon-kidenglish

面向 2–6 岁幼儿的英语启蒙 AI 动画短片工程：每个系列一个目录，每页一条 57 秒左右的短片，
流水线分 G1 剧本 → G2 角色定妆 → G3 分镜 → G4 视频片段 → G5 字幕/配音/配乐/合成。

## 仓库里有什么

| 目录 | 内容 | 状态 |
|---|---|---|
| `animals/` | 动物 47 页（page001–046 + page034b） | 成片 47 部 |
| `fruits/` | 水果 27 页（page047–061、066、071–081） | G1–G5 全完成 |
| `vegetables/` | 蔬菜 9 页（page062–065、067–070、082） | G1–G5 全完成 |
| `vehicles-transport/` | 交通工具（含工程车）20 页（page083–102） | 成片 20 部，6 页共 15 镜待补拍 |
| `alphabet/` | 字母 26 页 | 仅剧本初稿（G1） |
| `numbers/` `insects/` `dinosaurs/` | 数字 / 昆虫 / 恐龙 | 待产出 |
| `skills/` | 全流程 skill：脚本 + 方法论文档 + 提示词模板 | — |
| `_shared/` | 跨系列共用：源 PDF 索引说明、定妆图、审查页 | — |

每个系列：`work/pageNNN/` 是**入库件**（brief.json、剧本、海报 pageNNN.png、角色锚点 character/ref.png、
分镜体检 qa.json）；产物（分镜图、片段、配音、成片）在 `tmp/<系列>/pageNNN/`，不入库。

## 界面预览

**系列看板索引**（每个系列一张卡，点进去是逐页 G1–G5 详情 + 成片播放）

![看板索引](docs/images/series-index.png)

**逐页详情看板**（左侧页码列表 + 分页条，右侧 G1–G5 分阶段详情：剧本/角色/分镜/片段/成片）

![逐页看板](docs/images/page-board.png)

**车辆页修复审查**（逐镜「改前 / 改后」对比，带用户反馈时间点与车辆一致性评分）

![修复审查](docs/images/review.png)

## 快速上手

```bash
PY=.../kid-english/_env/.venv/bin/python     # 本机环境，不入库
$PY skills/kids-english-video/scripts/status.py --root fruits/work        # 每页 G1–G5 状态
$PY skills/kids-english-video/scripts/make_progress.py --root fruits/work  # 生成系列看板
bash skills/kids-english-video/scripts/run_stage.sh --stage g4 --pages page050 --root fruits/work
```

> 生图/生视频走内部网关，凭据不入库：需在 Macey 配置里填 `gateway_url` / `api_token`
> （见 `skills/kids-english-video/macey-skill-config.yaml`）。TTS 模型与 venv 同样不入库。

## 约定

- 每片 18–21 镜，`sum(duration)` 精确控制在 57 秒（上限 60 秒），每镜 2.2–3.4 秒
- 唯一性护栏：全片只出现一个角色，不出现人类、第二只动物、文字/地图/招牌
- 字幕逐字照抄海报（英/中），只加分句标点
- 每页必写矛盾清单、屏幕方向锁定、知识点覆盖核对

---

# 幼儿英语启蒙（kid-english）— 目录结构与规则

> 本文是
> `kid-english/`
> 的总契约，是所有分类与 skill 改动的
> **唯一口径**
> 。
> 改结构或改 skill 前先改本文。
> 更新：2026-10-19



***

## 一、目录结构



```
kid-english/                        ← 第一级：整个幼儿英语启蒙项目
  README.md               ← 本文（总契约）
  skills/                 ★ 唯一一份 skill，所有分类共用（脚本 + 方法论文档 + 提示词模板库）
  _env/                   ★ 共用运行环境，唯一一份：.venv、tts/（venv + 模型 + scripts + 参考音）
  doubao/                 规划、会话记录、系列与分类规划
  tools/                  手工批处理脚本与工具
  _shared/                ★ 跨系列共用素材与资料：ref/（PDF 索引）、downloads/（参考视频）、
                          characters/（共享定妆图）、prepare_*.py、审查页、旧看板
  animals/                动物 47 页（page001–046 + page034b）
  fruits/                 水果 27 页（page047–061、066、071–081）
  vegetables/             蔬菜 9 页（page062–065、067–070、082）
  vehicles-transport/     交通工具（含工程车）20 页（page083–102）
  alphabet/  numbers/  insects/  dinosaurs/
                          ← 第二级：其余分类目录（alphabet 已有 26 页剧本初稿）
  tmp/                    ★ 统一产物根：tmp/<系列>/pageNNN/（不入库，整目录打包上传网盘）
```

每个系列目录**只有数据**（结构同现有项目，去掉 skill 与环境）：



```
kid-english/<系列>/
  README.md          系列定位（从规划文档摘）+ 该系列的目录契约补充
  series.yaml        ★ 系列档案：skill 靠它区分题材（schema 见 §2.1）
  doubao/            该系列的规划、会话记录、系列与分类规划
  ref/               该系列源素材（海报页图 / 索引）
  downloads/         该系列参考视频
  work/pageNNN/      ★ 唯一工作单元（`work/` ≡ 现在的 `pages/`）的**入库件**：
                     brief.json / script*.md / g1_review.md / pageNNN.png / character/ref.png / storyboard/qa.json
  characters/        共享定妆图（被 pageNNN/character/ref.png 软链引用）
  index.html         系列看板（make_progress.py 生成，不入库）
```

产物不在系列目录里，统一在 `kid-english/tmp/<系列>/pageNNN/`：storyboard 图 / clips / parts / subs / voice / music / review / final。

### 关键原则



1. **skill 与运行环境都只有一份**：脚本、方法论文档、提示词模板库属通用层；`.venv` 与 `tts/`（venv + 模型 + 脚本 + 参考音）**共用一份**，放在 8 系列之上的 `_env/`。系列目录里既不放 `skills/`，也不放环境。

2. **一页两个根，入库件与产物物理分开**：`work/pageNNN/` 只放会进 git 的入库件，产物统一放 `kid-english/tmp/<系列>/pageNNN/`（含 `final/` 成片）。入库件与产物同名同级、一眼可辨，不再靠 `.gitignore` 白名单猜；脚本以 `--root <系列>/work` + `--tmp kid-english/tmp/<系列>` 双根寻址（产物根缺省自动探测，唯一权威定义 `skills/kids-english-video/scripts/_paths.py`）。**不设独立发布层**，成片留在页内 `tmp/<系列>/pageNNN/final/`。产物集中一处的好处：整目录打包上传网盘，git 侧一个 `kid-english/tmp/` 规则封死。

3. `pageNNN`**&#x20;保留源 PDF 页序**（page001 = PDF 第 1 页），跨系列天然不冲突；历史看板、审计、报告全按它对齐，不重编号。

4. **一份 skill 服务 8 系列，改动必须先判层级**：见 §2.2 标识规范 —— 这是本方案最容易出错的地方。



***

## 二、规则

### 2.1 skill 复用契约

#### 复用边界



| 层    | 内容                                                                                                                                                                                                                                                                                                                                | 归属                           | 改一次影响 |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- | ----- |
| 通用   | 流程与阶段划分（G1–G5）、`run_stage.sh` / `status.py` / `make_progress.py` / `gen_clips.py` / `gen_storyboard.py` / `build_video.py` / `make_subs.py` / `subtitle_style.py` / `check_subs_fit.py` / `make_music.py` / `make_sheet.py` / `make_review.py` / `qa_storyboard.py` / `api.py` / `sync_artifacts.sh` / `server_setup.sh` / 两个审计脚本 | `skills/kids-english-video/` | 8 系列  |
| 通用   | 方法论：`SKILL.md`、staged-generation / checkpoints / throughput / split-g4-g5 / script-review / tts-voice / pitfalls                                                                                                                                                                                                                  | 同上                           | 8 系列  |
| 通用   | 提示词模板库：风格骨架、角色定妆模板（animal /human/object/letter）、质检口径模板（default /vehicle/ …）                                                                                                                                                                                                                                                       | 同上                           | 8 系列  |
| 通用   | 运行环境：`.venv`、`tts/`（venv + 模型 + 脚本 + 参考音目录）—— **共用一份，不随系列复制**                                                                                                                                                                                                                                                                     | `_env/`                      | 8 系列  |
| 系列私有 | `series.yaml`、`ref/`、`downloads/`、`doubao/`、`work/pageNNN/{brief.json,script*.md,g1_review.md,pageNNN.png}`、产物层、系列专属参考音                                                                                                                                                                                                           | `<系列>/`                      | 只该系列  |

> `brief.json`
> 里的
> `style`
> /
> `character`
> /
> `qa_mode`
> 本来就是每项目自带，是 "换题材不改脚本" 的既有机制，继续沿用。

#### 系列档案 `<系列>/series.yaml`



```
name: vehicles                     # 系列标识（= 目录名）
name_cn: 交通工具                   # 中文名（看板/文档显示）
character_kind: human              # 角色定妆模板：animal / human / object / letter
qa_mode: vehicle                   # 质检口径模板：default / vehicle / …
guard: "EXACTLY ONE character in the entire frame. No other characters, no humans."
voice_ref: kid-english/_env/tts/ref/clone/ref_boy.wav   # G5 参考音（≤12s）；仓库相对路径（推荐）或绝对路径
voice_txt: kid-english/_env/tts/ref/clone/ref_boy.txt   # 同上，参考音对应的文本
voice_tag: boy                     # 配音输出目录名 <page>_<voice_tag>
source_index: ref/topics.json      # 可选：看板的未开工页/类别来源（没有就只列已开工页）
page_id: pageNNN                   # 页 ID 形式
share_subdir: vehicles             # 共享盘子目录名
```

**调用方式**：`_lib.sh` 的 `resolve_root()` 按下面的顺序定 work 根，一份 skill 服务所有分类：



1. `--root <分类>/work`（最明确，推荐）

2. `KIDS_VIDEO_PAGES_ROOT`（分机 / 批处理用，两台机器指向同一批项目）

3. `KIDS_VIDEO_SERIES=<分类>` → `<repo>/kid-english/<分类>/work`

4. 都没有时：`kid-english/` 下**只有一个**分类带 `work/` 就自动用它；**多个**分类则报错并列出，要求显式指定

`REPO` 仍由 `git rev-parse` 定（与布局无关），`PY` / `TTSROOT` 缺省为 `<repo>/kid-english/_env/.venv/bin/python` 与 `<repo>/kid-english/_env/tts`。

#### 题材绑定（现状清单）



| # | 现在写死的位置                                                                                                                                                 | 目标                                                                            |
| - | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 1 | `qa_storyboard.py:89` 默认口径 / `:114 VEHICLE_PROMPT`                                                                                                      | 口径搬到 `references/qa/<mode>.md`，档案选 `qa_mode`（切换机制 `:438` 已有，只差文案外置）           |
| 2 | `gen_storyboard.py:19` / `gen_clips.py:20` 的 `GUARD` 文案                                                                                                 | 档案 `guard` 字段                                                                 |
| 3 | `gen_character.py` 三视图 / 表情 prompt（写死耳朵、"about to pounce"）                                                                                              | 模板库按 `character_kind` 分文件                                                     |
| 4 | `make_progress.py:36/45` 读 `pages_data.json` 且字段名 `cn_animal`/`en_animal`；`:166/206` 读 `ref/pdf_pages/{topics,groups}.json`；`:177` 读 `_source/pNNN.png` | 字段名中性化（`name_cn`/`name_en`）+ 索引走档案 `source_index`                             |
| 5 | `run_stage.sh:200-208` 的 `ref_ant.wav` 与 `${p}_ant_slow`                                                                                                | 档案 `voice_ref` / `voice_txt` / `voice_tag`                                    |
| 6 | `server_setup.sh:59` 写死 `$REPO/english/.venv`、`_lib.sh:53` 按 `REPO` 推断环境位置                                                                              | 环境**共用一份**，路径只从配置 / 参数读（`KIDS_VIDEO_TTS_ROOT` / `--tts-root`，venv 同理），不按仓库布局猜 |

#### 复用成立与否的判据

**新增第 9 个系列（如 Shapes / Colors）能否零改代码跑起来**：建目录 → 写 `series.yaml` + 素材索引 → 写 `brief.json` → `run_stage.sh` 直接出片。能，就是真复用；一旦要动脚本，说明抽象漏了，**应该补档案字段，而不是加&#x20;**`if`。

### 2.2 标识规范：通用逻辑 vs 系列私有逻辑

一份 skill 被 8 系列共用，**改错层级 = 污染全部系列**。所以 skill 内每一处都要能被一眼认出属于哪一层。

**标识约定**



1. **文件头 scope 注释**（每个脚本、每篇 references 文档都要有）：`# scope: shared`；系列专属文件：`# scope: series:vehicles`。

2. **块级标识**（混合文件里逐块标）：`# --- [通用] … ---` / `# --- [系列私有: vehicles] … ---`。

3. **数据文件不标**：`<系列>/series.yaml` 本身就是系列私有层，不需要标识；skill 里出现某系列的字样即为违规。

**改动前的四问（判断流程）**



1. 这次改动跟**题材 / 素材 / 风格 / 音色**有关吗？无关 → 通用层。

2. 换一个系列（比如 alphabet）这条逻辑还成立吗？成立 → 通用层；不成立 → 系列私有。

3. 私有的话，能否用 `series.yaml` 的一个字段表达？能 → **加字段**（通用层读字段），不要写分支；不能 → 才在 skill 里加 `[系列私有: <name>]` 块，并让触发条件只认该系列的档案值。

4. 改完用**另一个系列**的档案跑一次 `run_stage.sh --dry-run`，确认没被带坏。

**自检清单（每次改 skill 后）**



* [ ] 改动的块带 `[通用]` 还是 `[系列私有: <name>]` 标识？

* [ ] 若是 `[通用]`：至少用 2 个系列的 `series.yaml` 各跑一次 dry-run

* [ ] 若是 `[系列私有]`：`grep` 确认触发条件只认该系列档案值，别的系列走不到这段

* [ ] 通用层里没有某个系列的字样（`小男孩` / `ref_ant` / `动物` / `_ant_slow` 之类）

* [ ] 通用层的修复一次改完 8 系列全受益，没有留在某个系列里

* [ ] 本节清单与代码保持一致

### 2.3 单页契约（`work/pageNNN/` = 入库件，`tmp/pageNNN/` = 产物）

**两个根，物理分开**：一页的东西按「会不会进 git」放进两个目录，同名同级、一眼可辨 —— 不再靠 `.gitignore` 白名单去猜哪个文件会进库。



```
<分类>/
  work/pageNNN/   入库件：brief.json、script.md / script_v2.md、g1_review.md、g3_review.md、
                pageNNN.png、character/ref.png、storyboard/qa.json
  work/characters/  多页共用的角色锚点实体（<id>.png）；页内 character/ref.png 是指向它的相对软链（§2.3.1）
  tmp/pageNNN/    产物：storyboard/（shotNN.png + sheet.png）、character/{turnaround,expressions}.png、
                clips/、parts/、subs/、voice/、music/、review/、final/、_prev*/
  index.html      分类看板（make_progress.py 生成，不入库；引用的路径都带 work/ tmp/ 前缀）
```

入库判据仍是「**不可再生**」，不是「在哪个目录」：手写 / 源件必须入库，可重跑的产物一律进 `tmp/`。



| 入库件（`work/pageNNN/`）                                           | 为什么必须入库                                                                                                                    |
| -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `brief.json`                                                   | 手写剧本的结构化结果，G2–G5 的**唯一参数来源**；分机执行时服务器跑 G4 必须拿到它                                                                            |
| `script.md` / `script_v2.md` / `g1_review.md` / `g3_review.md` | 纯手写，**唯一副本**，丢了不可恢复                                                                                                        |
| `storyboard/qa.json`                                           | 人工判定记录（`--accept` 记账），是 "人的决策"，不可再生；也是 G3 的门禁结果                                                                            |
| `pageNNN.png`                                                  | **台词唯一权威**（海报原图）—— 它是源素材，不是产物                                                                                              |
| `character/ref.png`                                            | 角色身份锚点，G4 在服务器上要用；虽 "可重出"，但同一 prompt 重出会漂移 → 实际不可再生。**多页共用同一角色时**，实体在 `work/characters/<id>.png`、页内是相对软链；独占角色的留在页内（§2.3.1） |



| 产物（`tmp/pageNNN/`）                                                  | 说明                                        |
| ------------------------------------------------------------------- | ----------------------------------------- |
| `character/turnaround.png` / `expressions.png`                      | ❌ G2 可重出（`ref.png` 除外，它是身份锚点，留在 `work/`）  |
| `storyboard/`（`shotNN.png` + `sheet.png`，除 `qa.json`）               | ❌ G3 产物，≈6 分钟 / 页                         |
| `clips/`                                                            | ❌ G4 产物，**走共享盘**（§2.5）                    |
| `voice/` `music/` `subs/`                                           | ❌ G5 产物，可重生成（voice 重录贵）                   |
| `parts/`                                                            | ❌ 纯 scratch，永不上共享盘                        |
| `final/`                                                            | ❌ 页内交付物（`movie.mp4` + `movie.mkv`），不另设发布层 |
| `review/` `_prev*` `_archive/` `_batch_log/` `_source/` `_review*/` | ❌ 复核板、旧版本、日志、拆页图                          |

#### 2.3.1 角色锚点：多页共用 → `work/characters/` + 页内相对软链



* **多页共用同一角色** → 实体只留一份 `work/characters/<id>.png`；各页 `work/pageNNN/character/ref.png` 是指向它的**相对软链** `../../characters/<id>.png`（相对路径，clone 到服务器后照样指得对）。

* **只被一页用的角色** → 原样留在 `work/pageNNN/character/ref.png`（页自包含）。

* **组由人指定，脚本不猜**；但内容不同时会拦下来，要替换得显式加 `--force`（防止 "看着像" 就合并）。

现有 3 组（用户指定）：`child-fruitveg` = `page047_v2 + page048–page082`（36 页）；`child-vehicle` = `page083–page102`（20 页）；`bella-butterfly` = `page034 + page034b`（2 页）。其余 46 页的锚点留在各自页内。

**工具**（写入侧 `anchor.py`，只读盘点 `anchor_audit.py`）：



```
# 建锚点 + 挂链（缺省 dry-run；--from 指定锚点实体从哪一页取）
python3 skills/kids-english-video/scripts/anchor.py link --root <分类>/work \
        --id child-fruitveg --pages page047_v2,page048-082 --from page048 --apply
python3 skills/kids-english-video/scripts/anchor.py check  --root <分类>/work   # 悬空/被展开/孤儿/不一致
python3 skills/kids-english-video/scripts/anchor.py unlink --root <分类>/work \
        --pages page083-102 --apply                                              # 回滚成实体副本
python3 skills/kids-english-video/scripts/anchor_audit.py --root <分类>/work     # 只读：谁和谁共用一张
python3 skills/kids-english-video/scripts/anchor_audit.py --root <分类>/work \
        --out <分类>/work/_audit/anchor_duplicates.md                            # 快照（已入库）
```

**为什么是相对软链 / 代价**：



* 一处改锚点全组生效（改角色只改 `characters/<id>.png`），"共用" 在目录上可见，本机磁盘省 91.7 MB。

* git 只存链接（mode `120000`，几十字节），**提交体积不变**。

* ⚠ clone 后必须 `core.symlinks=true`（Linux/macOS 默认）—— 否则软链会变成内容是路径的文本文件，`anchor.py check` 能查出来（旧库 `tmp/_source/` 那 102 个悬空软链是前车之鉴，动完锚点都跑一次 check）。

* `tar` / Finder / 网盘复制会把软链展开成多份（`git clone`、`cp -a` 不会）；跨机搬运走 git 即可。

* 回滚一条命令：`anchor.py unlink --pages <区间> --apply`。

**路径怎么指**（`<W>` = `<系列>/work/pageNNN`，`<T>` = `kid-english/tmp/<系列>/pageNNN`）：脚本一律 `--root <系列>/work`，产物根缺省自动探测到 `kid-english/tmp/<系列>`（也可显式 `--tmp`，权威定义在 `scripts/_paths.py`）。生成类脚本收显式 `--out`，所以调用方把产物路径指到 `tmp/`：



| 步骤    | 命令                                                                                                                             |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ |
| G2 定妆 | `gen_character.py --brief <W>/brief.json --out <T>/character --ref-out <W>/character/ref.png`                                  |
| G3 分镜 | `gen_storyboard.py --brief <W>/brief.json --out <T>/storyboard --ref <W>/character/ref.png`                                    |
| G3 拼板 | `make_sheet.py --brief <W>/brief.json --storyboard <T>/storyboard --out <T>/storyboard/sheet.png`                              |
| G3 质检 | `qa_storyboard.py --brief <W>/brief.json --out <W>/storyboard/qa.json --storyboard <T>/storyboard --ref <W>/character/ref.png` |
| G4 片段 | `run_stage.sh --stage g4 --pages pageNNN`（内部 `gen_clips.py --out <T>/clips` + `review_clips.py --out <T>/review/…`）            |
| G5 成片 | `run_stage.sh --stage g5 --pages pageNNN`（内部 `build_video.py --brief <W>/brief.json --project <T>`）                            |

**看板**：`make_progress.py --root <分类>/work` → 写 `<分类>/index.html`；它同时引用两个根（`work/pageNNN/pageNNN.png`、`tmp/pageNNN/final/movie.mp4`），所以**要按分类目录打开**（静态服务根 = `<分类>/`），不能写 `../`。日志在 `tmp/_batch_log/`，复核页在 `tmp/_review*/`。

`final/`**&#x20;存什么**（页内交付物：一页两份成片 + 一个标记）



| 文件               | 内容                            | 说明                                                    |
| ---------------- | ----------------------------- | ----------------------------------------------------- |
| `movie.mp4`      | 字幕**烧录**进画面                   | 发行用：任何播放器 / 平台都能看到字幕；≈35 MB / 页                       |
| `movie.mkv`      | 内封 **ASS 软字幕轨**               | 二次创作用：字幕可开关、可替换、可整条摘掉；≈35 MB / 页                      |
| `voice_mode.txt` | 4 字节，记录本页配音模式（如 `flow`）       | `build_video.py` 写、`audit_voice_cuts.py` 读（决定审计规则），别删 |
| `manifest.json`  | 文件数 + sha256 + 时长 / 分辨率 / 字幕轨 | **目标口径**，发布与共享盘交接校验用                                  |



* 单页 ≈ 60–75 MB（两版成片各约一半）。

* **不入库**（git 只留手写件）、**不跨机搬**（G5 在本机跑，成片不再上共享盘）。

* **不设独立发布层**：成片留在 `kid-english/tmp/<系列>/pageNNN/final/`；按系列发布时从各页目录收集。

**曾考虑但没选的写法**：把入库件集中到页内 `src/` 子目录、产物留页根。否决理由：产物数量远多于入库件，按产物走（`tmp/`）改动面更小、语义更直白，而且 `tmp/` 一句忽略规则就封住了 "产物误入 git" 这个老毛病。

### 2.4 git 入库规则

**git = 手写文本 + 海报 +&#x20;**`ref.png`**&#x20;+ 一份清单。其余全在 "产物层"。**



1. `.gitignore`：**产物整目录排除** —— `kid-english/tmp/` 一句封住所有产物（统一产物根）（§2.3 的两个根），另加少量兜底规则（`work/page*/{clips,parts,subs,voice,music,review,final}/`、`storyboard/*` 等）防手滑。⚠️ 旧库根 `.gitignore` 那句 `!/english/KidsEnglishAIVideos/pages/**` 是 "负向例外"，把忽略规则整个豁免了，正是 8.5 G 产物进库的原因 —— **新库没有这种写法**。

2. `.gitattributes`：`* text=auto`、`*.png binary`、`*.json -diff`；**视频（**`*.mp4`**&#x20;/&#x20;**`*.mkv`**）走 Git LFS**（`filter=lfs diff=lfs merge=lfs -text`）—— 库里只存 ≈130 B 指针，实体在远端 LFS 存储；另设 `core.quotepath=false`。

   ⚠️ **LFS 的三个前置条件**（缺任一条：拿到指针文件，或 push 直接失败）：① 本机装 `git-lfs`（`brew install git-lfs`）；② 本仓库启用过滤器 `git lfs install --local`（写进 `.git/config`，不影响其它库）；③ **远端服务器开启 LFS**（自建服务需在服务端配 LFS 存储目录；未开启时 `git push` 会在上传 LFS 对象时报错）。新克隆（含服务器）：`git lfs install && git lfs pull`。注：改这几行**必须赶在首次提交之前**——mp4/mkv 一旦以实体形态进过历史，改就得重写历史。

3. **大文件闸门**：pre-commit 钩子，单文件 > 5 MB 直接拒绝（素材走白名单）。0.7 G 的 `tts/demucs-venv` 能进库，就是因为没有闸门。

4. **入库清单自检**：`tools/check_tracked_size.py` 打印 "将入库的文件数 / 总体积 / 最大 10 个文件"，首次提交前必跑。

5. **首次提交拆两个 commit**：① 契约 + skill + 文本 ② 素材（将来要瘦身只动第二个）。

6. **tag 里程碑**：如 `pages-v1-103`，便于 "某页回到当时状态"。

### 2.5 共享盘交接契约（跨机接力）

产物不进 git 后，两台机器靠**共享盘**交接（不是 rsync over SSH）。



1. **挂载点走配置**：两端各自配 `KIDS_VIDEO_SHARE_ROOT`，不硬编码；脚本启动先**检测挂载点存在**，不存在就明确报错。

2. **目录约定**：`<share>/kid-english/<分类>/pageNNN/{character,storyboard,clips}/`；`parts/` **永不上共享盘**。

3. **搬什么**（源侧按 §2.3 的两个根取：入库件在 `work/`，产物在 `tmp/`）：

* 本机 → 服务器（G4 输入）：`work/pageNNN/brief.json` + `work/pageNNN/character/ref.png` + `tmp/pageNNN/storyboard/*.png`

* 服务器 → 本机（G5 输入）：`tmp/pageNNN/clips/*.mp4`

* G5 之后不再跨机（G5 在本机跑）。

1. **幂等 + 校验**：增量搬运，搬完写 / 校验 `manifest.json`（文件数 + sha256），对不上就报错。

2. **并发**：沿用 "同一页同一阶段不要两台机器同时跑"；按系列 /page 分目录，天然不冲突。

3. **保留策略**：共享盘上的 `clips/` 保留到该页成片验收通过，之后可清（成片在本机 `final/`）。



***

## 三、系列分类与规划

> 完整版本见
> `doubao/系列与分类规划.md`
> 。此处为摘要。

### 3.1 总体定位

面向 2\~6 岁幼儿英语启蒙的 AI 动画短视频，走「认知实物 + 基础词汇 + 趣味拟人」路线。以系列化栏目建立账号记忆点，按「刚需主线 / 差异化爆款 / 生活共鸣」三类角色组合发布。

### 3.2 最终锁定的 8 个系列



| # | 系列名    | 英文系列名                 | 一句话描述                       | 核心竞争优势                  | 首季集数                    | 每集大概内容                                        |
| - | ------ | --------------------- | --------------------------- | ----------------------- | ----------------------- | --------------------------------------------- |
| 1 | 字母系列   | Alphabet              | 英语启蒙核心刚需：字母 + 代表单词 + 发音     | 第一刚需，刚需流量稳定、可批量低成本制作    | \~34 集（26 字母 + 8 复习）    | 单字母 → 代表单词（Aa is for Apple）→ 发音 → 拟人动画 → 末尾跟读 |
| 2 | 数字系列   | Numbers               | 数字 1-20 + 数量对应 + 基础加减场景     | 刚需 + 多系列词汇复用，制作简单产量高    | \~28 集（数字 1\~20 + 8 加减） | 一个数字 → 数量对应 → 英文跟读 → 加减小互动                    |
| 3 | 动物系列   | Animals               | 幼儿最爱、辨识度最高，可无限扩展            | 幼儿最爱、认知面最广，最容易出爆款、可长期续产 | \~30\~50 集（可长期续产）       | 一种动物 → 英文名 + 叫声 + 动作动词 → 拟人动画 → 跟读            |
| 4 | 水果系列   | Fruits               | 贴近生活、家长共鸣强，延伸颜色 / 味道 / 数量句型 | 生活共鸣、家长转发率高、亲子共看        | 27 集（含 page066 牛油果）  | 一种水果 → 英文名 + 颜色 + 味道 → 数量句型 → 生活场景            |
| 5 | 蔬菜系列   | Vegetables           | 营养健康认知、贴近日常饮食，家长共鸣强   | 生活共鸣 + 健康主题，亲子共看        | 9 集（`vegetables/`，已完成）   | 一种蔬菜 → 英文名 + 颜色 + 口感 → 营养小常识 → 生活场景          |
| 6 | 昆虫系列   | Insects               | 细分冷门、内容稀缺，辨识度高              | 细分冷门竞品少，"独一份" 栏目辨识度高    | \~10\~15 集              | 一种昆虫 → 英文名 + 颜色 + 动作 → 可爱拟人动画 → 跟读            |
| 7 | 交通工具系列（含工程车） | Vehicles & Transport | 车系列：覆盖轿车 / 火车 / 飞机 / 轮船，工程车为子栏目 | 认知刚需 + 工程车爆款子类，覆盖面广     | `vehicles-transport/`（page083–102，已完成） | 一种车 → 英文名 + 行驶声音 + 行驶动作 → 场景动画（工程车专辑用动词 + 颜色） |
| 8 | 恐龙系列   | Dinosaurs             | 强 IP 感、高话题度，形成账号记忆点         | 强 IP 高话题、孩子天然狂热、易成固定栏目  | \~10\~12 集              | 一种恐龙 → 英文名 + 体型对比 → 趣味情节 → 跟读                 |

合计：待产出系列（字母 34 + 数字 28 + 昆虫 10~15 + 恐龙 10~12）约 82~89 集；已完成分类（`animals` 47 + `fruits` 27 + `vegetables` 9 + `vehicles-transport` 20）计 103 页。

### 3.3 分类结构（层级）



```
幼儿英语启蒙
├── A. 语言基础刚需类
│   ├── 字母系列（Alphabet）
│   └── 数字系列（Numbers）
│
├── B. 认知实物类
│   ├── 动物系列（Animals）
│   │   ├── 陆地动物
│   │   ├── 海洋生物
│   │   └── 昆虫系列（独立成列）
│   ├── 水果系列（Fruits）
│   ├── 蔬菜系列（Vegetables）
│   ├── 交通工具系列（Vehicles & Transport，含工程车子栏目）
│   └── 恐龙系列（Dinosaurs）
│
└── C. 特色栏目类
    └── （待定：可选扩展，如颜色形状、职业、身体部位等）
```

> 说明：昆虫已从「动物系列」中拆出独立成列，作为稀缺辨识度栏目；颜色 / 形状等概念类暂归入「特色栏目」，本期未锁入 8 系列。
> 目录落地：**已按系列物理拆分**（2026-11）。`动物 / 水果 / 蔬菜 / 交通工具（含工程车）` 各自独立成目录 —— `animals/` 47 页（page001–046 + page034b）、`fruits/` 27 页 = page047-061 + page071-081 + **page066 牛油果**、`vegetables/` 9 页 = page062-065 + page067-070 + page082、`vehicles-transport/` 20 页 = page083-102（工程车为其子栏目）。`字母 / 数字 / 昆虫 / 恐龙` 仍是待产出分类。**火龙果 page073 归水果**。

### 3.4 发布组合策略



* **日更主线**：字母 + 数字 + 动物 —— 保产量、夯实英语基础

* **穿插爆款**：交通工具（工程车专辑）、恐龙、昆虫 —— 做差异化、拉流量

* **生活共鸣**：水果、蔬菜、交通工具 —— 家长转发层

### 3.5 优先级总排序



1. 字母 > 2. 动物 > 3. 数字 > 4. 水果 > 5. 蔬菜 > 6. 昆虫 > 7. 交通工具（含工程车） > 8. 恐龙

### 3.6 后续可扩展方向（未锁定）

颜色形状、职业人物、身体部位、天气四季、太空星球、童谣儿歌等（按需补充）。



***

*目录结构与规则为权威口径；系列分类与规划为当前决策，具体选题、脚本、分镜等内容创作由负责人另行操刀。*