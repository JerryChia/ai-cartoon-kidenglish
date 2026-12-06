# 分步生成规则（跨会话接力）

本文件定义流水线的**阶段分组（G1–G5）**、每组之间的**交接契约**，以及批量作业时的执行顺序。
核心动机：**剧本/定妆/分镜是分钟级，视频片段是小时级**。两者混在一个会话里，慢阶段会把会话长时间占死，
且一旦中途失败就要整体重来。切成分组后，G1–G3 可以在一轮里批量跑完，G4 交给另一个会话（或另一晚）单独跑。

---

## 1. 阶段分组与交接契约

**两个根**（2026-10-19 起）：入库件在 `<分类>/work/pageNNN/`（下称 `<W>`），产物在 `<分类>/tmp/pageNNN/`（下称 `<T>`）；
`--root <分类>/work`，产物根 `--tmp`（缺省 `<root>/../tmp`，权威定义 `scripts/_paths.py`）。下表标出每步落在哪个根。

| 组 | 名称 | 输入 | 产物（交接契约） | 可脚本化 | 量级 |
|:--:|:---|:---|:---|:--:|:--|
| **G1** | 剧本与简报 | 海报 `pageNNN.png` + 原始 `script.md` | `[W]` `script_v2.md`、`brief.json` | 否（LLM 写作） | 分钟级 / 项目 |
| **G2** | 角色定妆 | `brief.json` | `[W]` `character/ref.png` + `[T]` `character/{turnaround,expressions}.png` | 是 | 3 张图 / 1–2 min |
| **G3** | 分镜图 | `brief.json` + `[W]` `character/ref.png` | `[T]` `storyboard/shotNN.png` + `sheet.png`；`[W]` `storyboard/qa.json` | 是 | N 张图 / ≈ 6 min |
| **G4** | 视频片段 | `brief.json` + `[T]` `storyboard/shotNN.png` | `[T]` `clips/shotNN.mp4` | 是 | N × 2–10 min / 15–70 min |
| **G5** | 字幕/配音/配乐/合成 | `brief.json` + `[T]` `clips/` | `[T]` `{subs,voice,music,parts,final}` | 是 | 分钟级 + 配音 7–20 min |

> 表中的耗时是**实测**（20 镜项目的墙钟，3 并发）。各阶段的真实瓶颈、`--jobs` 怎么定、
> 整批 72 页怎么排，见 **`throughput.md`**——排产前先读它，别凭印象估。

**唯一的交接面是文件**。G(n+1) 的执行者只读 G(n) 的产物，不需要知道 G(n) 是怎么做的、也不需要上一轮的对话上下文。

> **跨机器接力**：G4 是纯网络 I/O（不需要 GPU/TTS/字体），可以搬到常开的服务器上跑，G5 留在本机；
> 两个阶段之间**走共享盘**交接产物（产物不入 git，见 `split-g4-g5.md`）。
> 批量执行统一用 `scripts/run_stage.sh --stage g4|g5|all`，不要手搓循环。

---

## 2. 三条硬规则

### 规则 1 · 产物即契约，会话之间不传上下文
G4 会话开工前只做一件事：确认 `brief.json` 与 `storyboard/*.png` 齐备
（前者在 `work/`，后者在 `tmp/`——`status.py` 两个根都看）。

```bash
python3 scripts/status.py --root <分类>/work     # 一眼看出哪些项目 G1–G3 齐了、可以进 G4
```

### 规则 2 · 幂等 + 可续跑
所有生成脚本都**跳过已存在的产物**（`--force` 才重做）。因此：

- 中断后**重跑同一条命令**即可续跑，**不要删目录重来**（重来会浪费已花的生成时间）。
- 只想补某几镜：`--only shot07,shot12`。
- 单镜重做：`--only shot07 --force`。

### 规则 3 · 快慢分层，不要混在一个会话里
- **G1–G3 是快阶段**：一轮里可以把 N 个项目的剧本、定妆、分镜全部跑完（每页 G2+G3 实测约 8 分钟）。
- **G4 是慢阶段**：单段 2–10 分钟，一个项目 20 段 ≈ 15–70 分钟（3 并发），**比 G2+G3 贵 5–15 倍**。
  **不要和 G1–G3 放在同一个会话**，也不要在同一轮里一边等 G4 一边做别的。
- 批量作业的标准顺序：**先把所有项目的 G1–G3 跑完 → 检查分镜板 → 再统一跑 G4**。
  分镜图有问题在 G3 修只要几十秒，进了 G4 就是重生成 N 段视频。
- 瓶颈判定：**总工期由 G4 决定，不是 G3**（G3 是网络等待型、可多机并行；G4 并行会排队）。
  完整数据与排产建议见 `throughput.md`。

---

## 3. 各组的执行清单

### G1 剧本与简报（LLM 写作，无脚本）
1. 读 `<W>/pageNNN.png`（海报，台词与配图的唯一权威）与 `<W>/script.md`（旧草稿，保留不删）。
2. 按 `references/script-review.md` 做节拍拆解 / 四要素 / 动作过载 / 视觉流检测，写 `<W>/script_v2.md`。
3. 由 script_v2 落成 `<W>/brief.json`（模板见 `assets/brief.example.json`；参考实例 `animals/work/page002/brief.json`）。
4. 出口判据：`brief.json` 能通过 `python3 -c "import json;json.load(open('...'))"`，
   且 `sum(s['duration']) <= max_duration`。

### G2 角色定妆
```bash
python3 scripts/gen_character.py --brief <W>/brief.json --out <T>/character \
    --ref-out <W>/character/ref.png          # ref.png 是入库件，直接写进 work/
```
- 出口判据：`[T]/character/` 下 `turnaround.png`、`expressions.png` 齐全，且 `[W]/character/ref.png` 存在。
- **`ref.png`（单角色参考图）是 G3 的必需输入**，缺了它分镜的角色一致性无保障。

**多形态角色（生命周期 / 换装）**：同一页里角色要变形（蝌蚪 → 带腿蝌蚪 → 幼蛙）时，
每形态各出一张锚点，文件名 `ref-<形态>.png`，同样写进 `[W]/character/` 入库：

```bash
python3 scripts/gen_character.py --brief <W>/brief.json --out <T>/character \
    --ref-out <W>/character/ref-tadpole.png --ref-only \
    --character-text "<该形态的角色描述>"     # 覆盖 brief 顶层 character
```
- `--ref-only` 只出单角色参考图，跳过三视图/表情图（补形态锚点时不重复出前三张）。
- 形态锚点**不改**缺省 `ref.png`，两者并存；`stages` 里逐形态指定用哪张。

**G2b 固定物件（车辆 / 道具）定妆图** —— 页面里有"反复出现、必须同一件"的物件时做，与 G2 同一步：

- 产物：`[W]/pageNNN/vehicle/ref.png`（**入库件**，单张 3/4、带街景底、无文字）+
  `[T]/pageNNN/vehicle/turnaround.png`（四视图，给人看设计，不入库）。
- prompt 模板见 `prompts.md` §5.1；生成时拿**本页分镜裁出来的车身图**当 `refs`（同片同款）。
- 出口判据：`vehicle/ref.png` 存在且无文字；`brief.json` 顶层写好 `character_refs` 与 `refs`（见 G3）。
- 为什么不能省 / 为什么不能挂到 G4：见 `vehicle-pages.md`（含 A/B 实测数据）。

### G3 分镜图
```bash
python3 scripts/gen_storyboard.py --brief <W>/brief.json --out <T>/storyboard \
        --ref <W>/character/ref.png --jobs 3
python3 scripts/make_sheet.py --brief <W>/brief.json --storyboard <T>/storyboard --out <T>/storyboard/sheet.png
python3 scripts/qa_storyboard.py --brief <W>/brief.json --out <W>/storyboard/qa.json \
        --storyboard <T>/storyboard --ref <W>/character/ref.png --jobs 4
python3 scripts/qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard   # 车辆/道具页才要
```
（`gen_storyboard.py` 的缺省参考图是 `<out>/../character/ref.png`，在 tmp 根下取不到 `ref.png`，
所以**必须显式传**；`qa_storyboard.py` 同理。）
- **参考图分两类**（车辆/道具页要用，见 `pitfalls.md` #45）：
  `character_refs`（或 `--ref a.png,b.png`）只在 `guard=true` 的镜挂 —— 空镜挂主角锚点会把主角"吸"回画面；
  `refs` **每镜都挂** —— 页面的固定物件（扫地车、道具）定妆图放这里，否则"车在每镜各长一副样子"。
  ```jsonc
  "character_refs": ["character/ref.png"],
  "refs": ["vehicle/ref.png"]
  ```
  路径相对 `brief.json` 所在目录解析；`stages[].ref` 仍按老语义替换 `character_refs`（`refs` 照挂）。
- 出口判据：`storyboard/` 下 `shotNN.png` 数量 == `len(brief.shots)`，`sheet.png` 拼好，
  且 `qa.json` 的 `summary.fail == 0`（不合格镜次重出后再跑一次 `--only` 复验）；
  车辆/道具页另加 `qa_vehicle.json` 的 `ok == true`（跨镜一致性 ≥ 9/10）。
- **逐镜体检不可省**：`qa_storyboard.py` 用视觉模型对照 `scene` 查多角色 / 多动物 / 朝向 / 景别 /
  文字水印，把"哪几镜要重出"直接点出来。分镜板只能看整体感觉，看不住这些。
- 单镜重出：`gen_storyboard.py --only shot07,shot12 --force`（重出前留底到 `[T]/storyboard/_prev/`）。
- **多形态角色**：`brief.json` 顶层加 `stages`，每形态给「角色描述 + 锚点」，单镜用 `"stage": "<形态名>"` 选用；
  解析不到的镜次回落顶层 `character` 与 `--ref`。单镜也可直接用 `character` / `ref` 覆盖。
  ```jsonc
  "stages": {
    "tadpole":      {"character": "...", "ref": "character/ref-tadpole.png"},
    "tadpole-legs": {"character": "...", "ref": "character/ref-tadpole-legs.png"}
  },
  "shots": [ { "id": "shot06", "stage": "tadpole", "...": "..." } ]
  ```
  `ref` 用相对路径时按 `brief.json` 所在目录（即 `<W>/pageNNN/`）解析；锚点缺失会警告并回落缺省参考图。
  换形态的镜次必须同时改 `scene`（形态写进画面描述），否则 G4 的 `motion` 与首帧会打架。
- 重出后仍不达标但用户认可的偏差：`qa_storyboard.py --accept shot05`（记进 `summary.accepted`，
  不再算 `fail`，`status.py` 显示 `✅ N/N 接受M`）。**这类偏差不要在 G4 返工**，要改就回 G1 改 `scene`。
- 批量模式下把各项目汇总成复核页给用户：`python3 scripts/make_review.py --root <分类>/work --out <分类>/tmp/_review`
  （图片拷成同级 .jpg，页面打开就能看，不要用 `../` 上级路径）。

### G4 视频片段（**建议独立会话，可放服务器跑**）
```bash
# 推荐：直接用批量执行器（含前置把关 / 3 组并行 / 自动补漏 / 复查板 / 日志）
scripts/run_stage.sh --stage g4 --range 011 030 --jobs 3

# 等价的手工写法：
python3 scripts/gen_clips.py --brief <W>/brief.json --out <T>/clips --group 1/3 &
python3 scripts/gen_clips.py --brief <W>/brief.json --out <T>/clips --group 2/3 &
python3 scripts/gen_clips.py --brief <W>/brief.json --out <T>/clips --group 3/3 &
wait
python3 scripts/gen_clips.py --brief <W>/brief.json --out <T>/clips   # 补漏
python3 scripts/review_clips.py --clips <T>/clips --out <T>/review
```
- 出口判据：`[T]/clips/shotNN.mp4` 数量 == `len(brief.shots)`，且 `[T]/review/all_clips.png` 抽帧复查通过。
- 分组并行只开 **2–3 路**；网关会排队，开更多反而更慢（`references/pitfalls.md` #6）。
- **搬到服务器跑时**：服务器只需 `[W]/brief.json` + `[W]/character/ref.png` + `[T]/storyboard/`（走共享盘搬过去），
  跑完把 `[T]/clips/` 搬回来，先看 `[T]/review/all_clips.png` 再进 G5。见 `split-g4-g5.md`。

### G5 字幕 / 配乐 / 配音 / 合成
见 SKILL.md 第 6–7 节与 `references/tts-voice.md`。出口判据：`[T]/final/movie.mp4` 通过第 7 节验收清单。

- **只改了画面 / 时长时不要整段跑 G5**：G5 会重跑配音，F5 换 take 会改镜长、
  把成片总时长顶到上限（page094 实测 58.28s → 59.81s）。走 `make_subs.py` + `build_video.py`
  这条最短路径，配音与配乐沿用已有文件（见 SKILL.md §7、`pitfalls.md` #46）。
- 画面改动（G3/G4 重出）不影响 `subs/`、`voice/`、`music/` —— 它们的输入是 `brief.json` 与镜头时长。

---

## 4. 批量作业模板

假设要处理 `<分类>/work/page003` … `<分类>/work/page010`，本会话只做 G1–G3：

```bash
SKILL=<...>/skills/kids-english-video
PAGES=<...>/<分类>/work          # 入库件
TMP=<...>/<分类>/tmp             # 产物
for p in 003 004 005 006 007 008 009 010; do
  # G1 由 LLM 完成（script_v2.md + brief.json），此处假设已就绪
  python3 $SKILL/scripts/gen_character.py  --brief $PAGES/page$p/brief.json \
          --out $TMP/page$p/character --ref-out $PAGES/page$p/character/ref.png
done
for p in 003 004 005 006 007 008 009 010; do
  python3 $SKILL/scripts/gen_storyboard.py --brief $PAGES/page$p/brief.json \
          --out $TMP/page$p/storyboard --ref $PAGES/page$p/character/ref.png --jobs 2
done
python3 $SKILL/scripts/status.py --root $PAGES
```

另一个会话（或服务器）只做 G4：

```bash
scripts/run_stage.sh --stage g4 --range 003 010 --jobs 3      # 产物落 tmp/；分机交接走共享盘
```

第三个会话只做 G5：

```bash
scripts/run_stage.sh --stage g5 --range 003 010
```

> **并行度怎么定**：`--jobs 3` 是实测甜点。
> - G3 生图（带 `ref.png`）：并发 1 = 30.9 s/张、并发 3 = 3.4 张/分、**并发 6 只多 19% 吞吐但单张延迟翻倍**
>   （31 s → 89 s），所以 `--jobs 3`，别贪 6。
> - G4 生视频：**2–3 路是上限**，开更多每段反而更慢（`pitfalls.md` #6）。
> - 按项目并行（每项目一个进程）同理：一次最多 2–3 个项目。
> - 要更快只能**加机器/加独立配额**，不是加并发。数据与重测方法见 `throughput.md`。

---

## 5. 检查点在分步模式下的处理

`references/checkpoints.md` 的 C0–C8 是**单项目精细模式**的确认点。批量模式（用户明确要求"批量做完再一起看"）下按下列方式合并：

| 原检查点 | 批量模式处理 |
|:---|:---|
| C0 立项 | 一次问清全批共用参数（风格块、生图/生视频模型、时长上限、镜头数范围、配音方向） |
| C1/C2/C3 剧本 | **不停**，但把矛盾清单与处理方式写进各自的 `script_v2.md`，最后汇总成一张表给用户复核 |
| C4/C5 角色 | **不停**，G2 全部跑完后把 N 张三视图 + 表情图集中展示，一次性确认/挑重做 |
| C6 分镜板 | **G3 之后必停**——这是批量模式唯一不可省的检查点（分镜错 → G4 全部白跑） |
| C7/C8 | 属于 G5，留给成片会话 |

---

## 6. 与脚本的对应关系

| 脚本 | 所属组 | 幂等 | 备注 |
|:---|:--:|:--:|:---|
| `run_stage.sh` | 批量执行器 | 是 | `--stage g4\|g5\|all` + `--pages/--range`；前置把关、失败隔离、时长护栏、日志（产物落 `tmp/`） |
| `sync_artifacts.sh` | 代码/入库件同步 | — | 只剩 `status` / `pull`；产物不入 git，`push` 已停用（跨机走共享盘，见 `split-g4-g5.md`） |
| `server_setup.sh` | 环境 | — | 服务器跑 G4 的一次性初始化 + 连通性体检 |
| `gen_character.py` | G2 | 是 | `--force` 重做；三张图逐个判断存在性 |
| `gen_storyboard.py` | G3 | 是 | `--only` / `--force` / `--jobs` |
| `make_sheet.py` | G3 | 是 | 拼分镜板 |
| `gen_clips.py` | G4 | 是 | `--only` / `--group i/n` / `--force` / `--strict-motion` |
| `review_clips.py` | G4 | 是 | 抽帧拼板复查 |
| `bench_gateway.py` | 排产 | — | 测生图网关各并发档的延迟/吞吐，用来定 `--jobs`（见 `throughput.md` §5） |
| `status.py` | 全局 | — | 打印各项目 G1–G5 完成度（`--json` 供脚本消费） |